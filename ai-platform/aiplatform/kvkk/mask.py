"""Maskeleme ve geri açma.

    r = mask("TCKN 1234... olan Ali'ye ...")   → r.masked_text = "TCKN <TCKN_1> olan <KISI_1>'ye ..."
    unmask(llm_cevabi, r.mapping_id)            → yer tutucular özgün değerlerle değişir

Aynı değer aynı yer tutucuyu alır (`<KISI_1>` metin boyunca aynı kişi). Eşleme `mask_mappings` tablosunda
eşlemeye özel bir anahtarla şifreli saklanır; anahtar ayrı anahtar deposundadır (keystore.py).

Süreli anonimleştirme: her eşlemenin bir son kullanma anı vardır (`ttl_seconds`, varsayılan
`AIP_MASK_DEFAULT_TTL_SECONDS`). Süre dolunca geri açma reddedilir (MappingExpired) ve eşleme imha edilir:
anahtar güvenli silinir, şifreli içerik boşaltılır, geriye kişisel veri içermeyen imha kaydı kalır. Böylece
maskeli metin süre boyunca takma adlı (geri açılabilir), süre sonunda platform içinde geri döndürülemez olur.
"""

from __future__ import annotations

import json
import logging
import os
import re
import secrets
import threading
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any

from ..config import get_settings
from ..db import session_scope
from .models import MaskMapping, ensure_tables, utcnow
from .recognizers import DEFAULT_THRESHOLD, scan_text

log = logging.getLogger("aiplatform.kvkk")

# Varlık tipi → yer tutucu etiketi (Türkçe, ASCII)
PLACEHOLDER_LABELS: dict[str, str] = {
    "TR_TCKN": "TCKN",
    "TR_VKN": "VKN",
    "TR_IBAN": "IBAN",
    "TR_PHONE": "TELEFON",
    "TR_PLATE": "PLAKA",
    "EMAIL_ADDRESS": "EPOSTA",
    "DATE_OF_BIRTH": "DOGUM_TARIHI",
    "PERSON": "KISI",
    "ADDRESS": "ADRES",
    "LOCATION": "ADRES",
    "ORGANIZATION": "KURUM",
    "HEALTH": "SAGLIK",
}
PLACEHOLDER_RE = re.compile(r"<([A-Z][A-Z_]*_\d+)>")


def _label(entity_type: str) -> str:
    return PLACEHOLDER_LABELS.get(entity_type, re.sub(r"[^A-Z_]", "", entity_type.upper()) or "VARLIK")


def _norm_value(value: str) -> str:
    """Aynı değerin farklı yazımları (boşluklu IBAN, büyük/küçük e-posta) aynı yer tutucuyu alsın."""
    return re.sub(r"\s+", " ", value.strip()).casefold()


@dataclass
class MaskResult:
    masked_text: str
    mapping_id: str
    findings: list[dict]
    meta: dict = field(default_factory=dict)

    @property
    def count(self) -> int:
        return len(self.findings)

    def to_dict(self) -> dict:
        return {
            "masked_text": self.masked_text,
            "mapping_id": self.mapping_id,
            "findings": self.findings,
            "meta": self.meta,
        }


# ----------------------------------------------------------------------------- şifreleme

_fernet_lock = threading.Lock()


def _key_file():
    return get_settings().data_dir / "kvkk.key"


def _fernet():
    """Fernet nesnesi; `cryptography` yoksa None."""
    try:
        from cryptography.fernet import Fernet
    except ImportError:
        return None
    path = _key_file()
    with _fernet_lock:
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            key = Fernet.generate_key()
            fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as f:
                f.write(key)
        key = path.read_bytes().strip()
    return Fernet(key)


def _encode(mapping: dict) -> tuple[str, bool]:
    raw = json.dumps(mapping, ensure_ascii=False)
    f = _fernet()
    if f is None:
        return raw, False
    return f.encrypt(raw.encode("utf-8")).decode("ascii"), True


def _decode(stored: str, encrypted: bool) -> dict:
    if not encrypted:
        return json.loads(stored)
    f = _fernet()
    if f is None:
        raise RuntimeError("Eşleme şifreli ama 'cryptography' paketi kurulu değil")
    return json.loads(f.decrypt(stored.encode("ascii")).decode("utf-8"))


# ----------------------------------------------------------------------------- eşleme deposu

MIN_TTL_SECONDS = 60


class MappingExpired(KeyError):
    """Eşleme vardı ama süresi doldu veya imha edildi; geri açılamaz."""

    def __init__(self, mapping_id: str, expires_at: datetime | None, destroyed_at: datetime | None):
        super().__init__(mapping_id)
        self.mapping_id, self.expires_at, self.destroyed_at = mapping_id, expires_at, destroyed_at

    def __str__(self) -> str:
        when = self.destroyed_at or self.expires_at
        return f"Eşlemenin süresi doldu ve imha edildi ({when.isoformat(timespec='seconds') if when else '?'} UTC)"


def default_ttl_seconds() -> int:
    s = get_settings()
    return int(s.mask_default_ttl_seconds or s.audit_retention_days * 86400)


def clamp_ttl(ttl_seconds: float | None) -> int:
    """Süreyi [60 sn, AIP_MASK_MAX_TTL_SECONDS] aralığına çeker; None → varsayılan."""
    if ttl_seconds is None:
        return default_ttl_seconds()
    try:
        ttl = int(ttl_seconds)
    except (TypeError, ValueError) as e:
        raise ValueError("ttl_seconds tam sayı olmalı") from e
    if ttl < MIN_TTL_SECONDS:
        raise ValueError(f"ttl_seconds en az {MIN_TTL_SECONDS} olmalı")
    return min(ttl, int(get_settings().mask_max_ttl_seconds))


def _effective_expiry(row: MaskMapping) -> datetime:
    if row.expires_at is not None:
        return row.expires_at
    # süre alanı olmayan eski kayıtlar: genel saklama süresi
    return row.created_at + timedelta(days=get_settings().audit_retention_days)


def _fernet_from(key: bytes):
    from cryptography.fernet import Fernet

    return Fernet(key)


def _counts(placeholders: dict[str, str]) -> str:
    out: dict[str, int] = {}
    for ph in placeholders:
        label = ph.strip("<>").rsplit("_", 1)[0]
        out[label] = out.get(label, 0) + 1
    return json.dumps(out, ensure_ascii=False)


def _save_mapping(
    mapping_id: str, mapping: dict, *, expires_at: datetime | None = None, created_by: str | None = None
) -> None:
    from . import keystore

    ensure_tables()
    raw = json.dumps(mapping, ensure_ascii=False)
    with session_scope() as s:
        row = s.get(MaskMapping, mapping_id)
        if row is not None and row.destroyed_at is not None:
            raise MappingExpired(mapping_id, row.expires_at, row.destroyed_at)
        scheme = row.key_scheme if row is not None else "per_mapping"
        if scheme == "per_mapping" and _fernet() is not None:
            key = keystore.get(mapping_id)
            if key is None:
                from cryptography.fernet import Fernet

                key = Fernet.generate_key()
                keystore.put(mapping_id, key)
            stored, encrypted = _fernet_from(key).encrypt(raw.encode("utf-8")).decode("ascii"), True
        else:
            scheme = "master" if row is not None else "plain"
            stored, encrypted = _encode(mapping)
        counts = _counts(mapping.get("placeholders", {}))
        if row is None:
            s.add(
                MaskMapping(
                    mapping_id=mapping_id,
                    mapping_json=stored,
                    encrypted=encrypted,
                    created_at=utcnow(),
                    expires_at=expires_at,
                    key_scheme=scheme,
                    created_by=created_by,
                    entity_counts=counts,
                )
            )
        else:
            row.mapping_json, row.encrypted, row.entity_counts = stored, encrypted, counts


def _decode_row(row: MaskMapping) -> dict:
    if row.key_scheme == "per_mapping":
        from . import keystore

        key = keystore.get(row.mapping_id)
        if key is None:  # anahtar silinmiş: içerik kalıcı olarak okunamaz
            raise MappingExpired(row.mapping_id, row.expires_at, row.destroyed_at or utcnow())
        return json.loads(_fernet_from(key).decrypt(row.mapping_json.encode("ascii")).decode("utf-8"))
    return _decode(row.mapping_json, row.encrypted)


def load_mapping(mapping_id: str) -> dict | None:
    """Eşlemeyi çözer. Yoksa None; süresi dolmuşsa imha eder ve MappingExpired fırlatır."""
    ensure_tables()
    with session_scope() as s:
        row = s.get(MaskMapping, mapping_id)
        if row is None:
            return None
        if row.destroyed_at is not None:
            raise MappingExpired(mapping_id, row.expires_at, row.destroyed_at)
        if _effective_expiry(row) <= utcnow():
            expires = row.expires_at
        else:
            return _decode_row(row)
    destroy([mapping_id], reason="expired")
    raise MappingExpired(mapping_id, expires, utcnow())


def mapping_info(mapping_id: str) -> dict | None:
    """Kişisel veri içermeyen durum: süre, kalan saniye, varlık sayıları. Süresi dolmuşsa önce imha eder."""
    ensure_tables()
    with session_scope() as s:
        row = s.get(MaskMapping, mapping_id)
        if row is None:
            return None
        expired_now = row.destroyed_at is None and _effective_expiry(row) <= utcnow()
    if expired_now:
        destroy([mapping_id], reason="expired")
    with session_scope() as s:
        row = s.get(MaskMapping, mapping_id)
        exp = _effective_expiry(row)
        remaining = max(0, int((exp - utcnow()).total_seconds())) if row.destroyed_at is None else 0
        return {
            "mapping_id": row.mapping_id,
            "state": "destroyed" if row.destroyed_at else "active",
            "created_at": row.created_at.isoformat(timespec="seconds") + "Z",
            "expires_at": exp.isoformat(timespec="seconds") + "Z",
            "remaining_seconds": remaining,
            "destroyed_at": row.destroyed_at.isoformat(timespec="seconds") + "Z"
            if row.destroyed_at
            else None,
            "destroy_reason": row.destroy_reason,
            "entity_counts": json.loads(row.entity_counts) if row.entity_counts else {},
            "created_by": row.created_by,
            "crypto_shredding": row.key_scheme == "per_mapping",
        }


def destroy(mapping_ids: list[str], reason: str = "manual") -> int:
    """Eşlemeleri imha eder: anahtar güvenli silinir, içerik boşaltılır, imha kaydı kalır."""
    from . import keystore

    ensure_tables()
    now = utcnow()
    done: list[str] = []
    with session_scope() as s:
        for mid in mapping_ids:
            row = s.get(MaskMapping, mid)
            if row is None or row.destroyed_at is not None:
                continue
            row.mapping_json = ""
            row.encrypted = False
            row.destroyed_at = now
            row.destroy_reason = reason
            done.append(mid)
    keystore.shred(done)
    if done:
        log.info("KVKK: %d eşleme imha edildi (%s)", len(done), reason)
    return len(done)


def delete_mapping(mapping_id: str) -> bool:
    """Geriye dönük ad: eşlemeyi hemen imha eder."""
    return destroy([mapping_id], reason="manual") == 1


def destroy_expired() -> int:
    """Süresi dolan bütün eşlemeleri imha eder (arka plan süpürücüsü çağırır)."""
    ensure_tables()
    now = utcnow()
    legacy_cutoff = now - timedelta(days=get_settings().audit_retention_days)
    with session_scope() as s:
        ids = [
            r.mapping_id
            for r in s.query(MaskMapping.mapping_id, MaskMapping.expires_at, MaskMapping.created_at).filter(
                MaskMapping.destroyed_at.is_(None)
            )
            if (r.expires_at is not None and r.expires_at <= now)
            or (r.expires_at is None and r.created_at < legacy_cutoff)
        ]
    return destroy(ids, reason="expired")


def purge_expired(days: int | None = None) -> int:
    """Süresi dolanları imha eder; ayrıca saklama süresini aşan imha kayıtlarını tamamen siler."""
    n = destroy_expired()
    keep = get_settings().audit_retention_days if days is None else days
    cutoff = utcnow() - timedelta(days=keep)
    with session_scope() as s:
        s.query(MaskMapping).filter(
            MaskMapping.destroyed_at.is_not(None), MaskMapping.destroyed_at < cutoff
        ).delete()
    return n


def list_mappings(include_destroyed: bool = False, limit: int = 200) -> list[dict]:
    ensure_tables()
    destroy_expired()
    with session_scope() as s:
        q = s.query(MaskMapping.mapping_id)
        if not include_destroyed:
            q = q.filter(MaskMapping.destroyed_at.is_(None))
        ids = [r.mapping_id for r in q.order_by(MaskMapping.created_at.desc()).limit(limit)]
    return [i for i in (mapping_info(mid) for mid in ids) if i]


# ----------------------------------------------------------------------------- maskeleyici


class Masker:
    """Bir istek boyunca birden çok metni aynı eşlemeyle maskeler (aynı değer → aynı yer tutucu).

    `persist=False` iken eşleme yalnız bellekte tutulur (ör. akış yanıtı aynı süreçte geri açılacaksa).
    """

    def __init__(
        self,
        mapping_id: str | None = None,
        *,
        entities=None,
        threshold: float = DEFAULT_THRESHOLD,
        ttl_seconds: int | None = None,
        created_by: str | None = None,
    ):
        self.mapping_id = mapping_id or f"m_{uuid.uuid4().hex}"
        self.entities = list(entities) if entities else None
        self.threshold = threshold
        self.ttl_seconds = clamp_ttl(ttl_seconds)
        self.expires_at = utcnow() + timedelta(seconds=self.ttl_seconds)
        self.created_by = created_by
        self.placeholders: dict[str, str] = {}  # yer tutucu → özgün değer
        self._by_value: dict[str, str] = {}  # (etiket|normalize değer) → yer tutucu
        self._counters: dict[str, int] = {}
        self.findings: list[dict] = []
        self.meta: dict = {}
        if mapping_id:
            existing = load_mapping(mapping_id)  # süresi dolmuşsa MappingExpired
            if existing:
                self._restore(existing)
                info = mapping_info(mapping_id) or {}
                if info.get("expires_at"):  # var olan eşleme genişletilir ama süresi uzamaz
                    self.expires_at = datetime.fromisoformat(info["expires_at"].rstrip("Z"))

    def _restore(self, data: dict) -> None:
        self.placeholders = dict(data.get("placeholders", {}))
        self._by_value = dict(data.get("by_value", {}))
        self._counters = {k: int(v) for k, v in data.get("counters", {}).items()}

    def to_mapping(self) -> dict:
        return {"placeholders": self.placeholders, "by_value": self._by_value, "counters": self._counters}

    def _placeholder_for(self, entity_type: str, value: str) -> str:
        label = _label(entity_type)
        key = f"{label}|{_norm_value(value)}"
        ph = self._by_value.get(key)
        if ph is None:
            n = self._counters.get(label, 0) + 1
            self._counters[label] = n
            ph = f"<{label}_{n}>"
            self._by_value[key] = ph
            self.placeholders[ph] = value
        return ph

    def mask_text(self, text: str) -> str:
        if not text:
            return text
        findings, meta = scan_text(text, self.entities, self.threshold)
        self.meta = meta
        out: list[str] = []
        pos = 0
        for f in findings:
            ph = self._placeholder_for(f.entity_type, f.text)
            out.append(text[pos : f.start])
            out.append(ph)
            pos = f.end
            rec = f.public()
            rec["placeholder"] = ph
            self.findings.append(rec)
        out.append(text[pos:])
        return "".join(out)

    def unmask_text(self, text: str) -> str:
        return unmask_with(text, self.placeholders)

    @property
    def count(self) -> int:
        return len(self.findings)

    def save(self) -> str:
        _save_mapping(
            self.mapping_id, self.to_mapping(), expires_at=self.expires_at, created_by=self.created_by
        )
        return self.mapping_id

    def expiry_meta(self) -> dict:
        remaining = max(0, int((self.expires_at - utcnow()).total_seconds()))
        return {"expires_at": self.expires_at.isoformat(timespec="seconds") + "Z", "ttl_seconds": remaining}


def unmask_with(text: str, placeholders: dict[str, str]) -> str:
    if not text or not placeholders:
        return text
    return PLACEHOLDER_RE.sub(lambda m: placeholders.get(f"<{m.group(1)}>", m.group(0)), text)


# ----------------------------------------------------------------------------- dış API


def mask(
    text: str,
    entities: list[str] | None = None,
    *,
    mapping_id: str | None = None,
    threshold: float = DEFAULT_THRESHOLD,
    ttl_seconds: int | None = None,
    created_by: str | None = None,
) -> MaskResult:
    """Metni maskeler, eşlemeyi kaydeder. `mapping_id` verilirse var olan (süresi dolmamış) eşleme genişletilir;
    `ttl_seconds` yeni eşlemenin ömrüdür (var olan eşlemenin süresi uzamaz)."""
    m = Masker(
        mapping_id, entities=entities, threshold=threshold, ttl_seconds=ttl_seconds, created_by=created_by
    )
    masked = m.mask_text(text)
    m.save()
    return MaskResult(
        masked_text=masked, mapping_id=m.mapping_id, findings=m.findings, meta={**m.meta, **m.expiry_meta()}
    )


def mask_data(
    data: Any,
    entities: list[str] | None = None,
    *,
    mapping_id: str | None = None,
    threshold: float = DEFAULT_THRESHOLD,
    ttl_seconds: int | None = None,
    created_by: str | None = None,
) -> dict:
    """Kayıt listesi / JSON içindeki bütün metinleri TEK eşlemeyle maskeler: aynı kişi her kayıtta aynı takma adı alır."""
    m = Masker(
        mapping_id, entities=entities, threshold=threshold, ttl_seconds=ttl_seconds, created_by=created_by
    )
    masked = mask_structure(data, m)
    m.save()
    return {
        "data": masked,
        "mapping_id": m.mapping_id,
        "findings": m.findings,
        "meta": {**m.meta, **m.expiry_meta()},
    }


def unmask(text: str, mapping_id: str) -> str:
    mapping = load_mapping(mapping_id)
    if mapping is None:
        raise KeyError(f"Eşleme bulunamadı: {mapping_id}")
    return unmask_with(text, mapping.get("placeholders", {}))


def unmask_data(data: Any, mapping_id: str) -> Any:
    mapping = load_mapping(mapping_id)
    if mapping is None:
        raise KeyError(f"Eşleme bulunamadı: {mapping_id}")
    return unmask_structure(data, mapping.get("placeholders", {}))


def scan(
    text: str,
    entities: list[str] | None = None,
    threshold: float = DEFAULT_THRESHOLD,
    include_text: bool = False,
) -> dict:
    findings, meta = scan_text(text, entities, threshold)
    return {"findings": [f.public(include_text) for f in findings], "meta": meta}


# ----------------------------------------------------------------------------- yapısal veri


_SKIP_KEYS = {"image", "file", "audio", "mapping_id", "image_url", "url", "data"}
_B64_RE = re.compile(r"^[A-Za-z0-9+/=\s]+$")


def _skip_string(key: str | None, value: str) -> bool:
    if key in _SKIP_KEYS:
        return True
    return len(value) > 256 and " " not in value[:256] and bool(_B64_RE.match(value[:4096]))


def mask_structure(obj: Any, masker: Masker, key: str | None = None) -> Any:
    """Sözlük/liste içindeki bütün metin değerlerini maskeler (base64 ve dosya alanları hariç)."""
    if isinstance(obj, str):
        return obj if _skip_string(key, obj) else masker.mask_text(obj)
    if isinstance(obj, dict):
        return {k: mask_structure(v, masker, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [mask_structure(v, masker, key) for v in obj]
    return obj


def unmask_structure(obj: Any, placeholders: dict[str, str]) -> Any:
    if isinstance(obj, str):
        return unmask_with(obj, placeholders)
    if isinstance(obj, dict):
        return {k: unmask_structure(v, placeholders) for k, v in obj.items()}
    if isinstance(obj, list):
        return [unmask_structure(v, placeholders) for v in obj]
    return obj


class StreamUnmasker:
    """Akış (SSE) yanıtında parça parça gelen metni geri açar; bölünmüş yer tutucuyu tamponda bekletir."""

    _MAX_PENDING = 40

    def __init__(self, placeholders: dict[str, str]):
        self.placeholders = placeholders
        self._buf = ""

    def feed(self, chunk: str) -> str:
        self._buf += chunk or ""
        cut = self._buf.rfind("<")
        if cut != -1 and ">" not in self._buf[cut:] and len(self._buf) - cut < self._MAX_PENDING:
            ready, self._buf = self._buf[:cut], self._buf[cut:]
        else:
            ready, self._buf = self._buf, ""
        return unmask_with(ready, self.placeholders)

    def flush(self) -> str:
        ready, self._buf = self._buf, ""
        return unmask_with(ready, self.placeholders)


def new_secret_token() -> str:  # yardımcı: tahmin edilemez kimlikler
    return secrets.token_hex(16)


__all__ = [
    "PLACEHOLDER_LABELS",
    "MappingExpired",
    "MaskResult",
    "Masker",
    "StreamUnmasker",
    "delete_mapping",
    "destroy",
    "destroy_expired",
    "list_mappings",
    "load_mapping",
    "mapping_info",
    "mask",
    "mask_data",
    "mask_structure",
    "purge_expired",
    "scan",
    "unmask",
    "unmask_data",
    "unmask_structure",
    "unmask_with",
]
