"""Süreli anonimleştirme: eşleme ömrü, süre dolunca imha, kripto-silme, imha kaydı, yapısal veri, API."""

from __future__ import annotations

import importlib
import sqlite3
from datetime import timedelta

import pytest
from fastapi.testclient import TestClient

from aiplatform.db import session_scope
from aiplatform.kvkk import keystore
from aiplatform.kvkk.models import MaskMapping, utcnow
from aiplatform.kvkk.tckn import generate_valid_tckn

km = importlib.import_module("aiplatform.kvkk.mask")  # paket `mask` fonksiyonunu dışa aktardığı için

TCKN = generate_valid_tckn(42)
TEXT = f"Müşteri TCKN {TCKN}, e-posta ayse@ornek.com, tel 0532 123 45 67"


def _age(mapping_id: str, seconds: int) -> None:
    """Eşlemenin son kullanma anını `seconds` geriye çek (saat beklemeden süre dolumu)."""
    with session_scope() as s:
        row = s.get(MaskMapping, mapping_id)
        row.expires_at = row.expires_at - timedelta(seconds=seconds)


def test_ttl_sets_expiry_and_roundtrip_within_window():
    r = km.mask(TEXT, ttl_seconds=3600)
    assert TCKN not in r.masked_text
    assert 3590 <= r.meta["ttl_seconds"] <= 3600 and r.meta["expires_at"].endswith("Z")
    assert km.unmask(r.masked_text, r.mapping_id) == TEXT
    info = km.mapping_info(r.mapping_id)
    assert info["state"] == "active" and info["crypto_shredding"] is True
    assert info["entity_counts"] == {"TCKN": 1, "EPOSTA": 1, "TELEFON": 1}


def test_after_expiry_unmask_refused_and_mapping_destroyed():
    r = km.mask(TEXT, ttl_seconds=3600)
    _age(r.mapping_id, 3601)
    with pytest.raises(km.MappingExpired) as e:
        km.unmask(r.masked_text, r.mapping_id)
    assert "süresi doldu" in str(e.value)
    info = km.mapping_info(r.mapping_id)
    assert (
        info["state"] == "destroyed"
        and info["destroy_reason"] == "expired"
        and info["remaining_seconds"] == 0
    )
    with session_scope() as s:
        assert s.get(MaskMapping, r.mapping_id).mapping_json == ""


def test_crypto_shredding_old_backup_cannot_be_decrypted(tmp_path):
    """Veritabanının süre dolmadan alınmış yedeği bile, anahtar silindikten sonra çözülemez."""
    r = km.mask(TEXT, ttl_seconds=3600)
    with session_scope() as s:
        backup_ciphertext = s.get(MaskMapping, r.mapping_id).mapping_json  # "yedek"
    assert TCKN not in backup_ciphertext and keystore.get(r.mapping_id) is not None
    km.destroy([r.mapping_id], reason="manual")
    assert keystore.get(r.mapping_id) is None
    # anahtar deposu dosyasında da kalmadı (secure_delete)
    raw = keystore.keystore_path().read_bytes()
    assert r.mapping_id.encode() not in raw
    with sqlite3.connect(keystore.keystore_path()) as c:
        assert c.execute("SELECT COUNT(*) FROM mapping_keys").fetchone()[0] == 0


def test_extending_existing_mapping_keeps_original_expiry_and_placeholders():
    r1 = km.mask(f"İlk kayıt: TCKN {TCKN}", ttl_seconds=600)
    r2 = km.mask(f"İkinci kayıt: yine TCKN {TCKN}", mapping_id=r1.mapping_id, ttl_seconds=86400)
    assert r2.mapping_id == r1.mapping_id
    assert "<TCKN_1>" in r1.masked_text and "<TCKN_1>" in r2.masked_text  # aynı kişi aynı takma ad
    assert r2.meta["ttl_seconds"] <= 600  # süre uzamaz
    _age(r1.mapping_id, 601)
    with pytest.raises(km.MappingExpired):
        km.mask("üçüncü", mapping_id=r1.mapping_id)


def test_mask_data_consistent_across_records():
    rows = [
        {"musteri": "Ayşe", "not": f"TCKN {TCKN} aradı"},
        {"musteri": "Ayşe", "not": f"Yine {TCKN} için iade"},
        {"musteri": "Ali", "not": "e-posta ali@ornek.com"},
    ]
    out = km.mask_data(rows, ttl_seconds=3600)
    assert out["data"][0]["not"] == "TCKN <TCKN_1> aradı"
    assert out["data"][1]["not"] == "Yine <TCKN_1> için iade"  # aynı kişi, ayrı kayıtta aynı takma ad
    assert out["data"][2]["not"] == "e-posta <EPOSTA_1>"
    assert km.unmask_data(out["data"], out["mapping_id"]) == rows


def test_sweeper_destroys_only_expired():
    a = km.mask(TEXT, ttl_seconds=60)
    b = km.mask(TEXT, ttl_seconds=3600)
    _age(a.mapping_id, 61)
    assert km.destroy_expired() == 1
    assert km.mapping_info(a.mapping_id)["state"] == "destroyed"
    assert km.mapping_info(b.mapping_id)["state"] == "active"
    assert km.destroy_expired() == 0


def test_ttl_bounds(monkeypatch):
    from aiplatform.config import reset_settings

    with pytest.raises(ValueError):
        km.mask(TEXT, ttl_seconds=10)
    monkeypatch.setenv("AIP_MASK_MAX_TTL_SECONDS", "7200")
    reset_settings()
    assert km.mask(TEXT, ttl_seconds=999999).meta["ttl_seconds"] <= 7200
    monkeypatch.setenv("AIP_MASK_DEFAULT_TTL_SECONDS", "900")
    reset_settings()
    assert km.mask(TEXT).meta["ttl_seconds"] <= 900


def test_legacy_rows_without_expiry_use_retention_days():
    r = km.mask(TEXT, ttl_seconds=3600)
    with session_scope() as s:
        row = s.get(MaskMapping, r.mapping_id)
        row.expires_at = None
        row.created_at = utcnow() - timedelta(days=400)
    assert km.destroy_expired() == 1


# ------------------------------------------------------------------ API


@pytest.fixture
def client():
    from aiplatform.api.app import create_app

    with TestClient(create_app()) as c:
        yield c


def test_api_ttl_flow(client):
    r = client.post("/api/kvkk/mask", json={"text": TEXT, "ttl_seconds": 3600}).json()
    mid = r["mapping_id"]
    assert r["meta"]["ttl_seconds"] > 3500
    st = client.get(f"/api/kvkk/mappings/{mid}").json()
    assert st["state"] == "active" and st["entity_counts"]["TCKN"] == 1 and TCKN not in str(st)
    u = client.post("/api/kvkk/unmask", json={"text": r["masked_text"], "mapping_id": mid}).json()
    assert u["text"] == TEXT and u["remaining_seconds"] > 3500
    assert client.get("/api/kvkk/mappings").json()["items"][0]["mapping_id"] == mid

    d = client.delete(f"/api/kvkk/mappings/{mid}").json()
    assert d["state"] == "destroyed" and d["destroy_reason"] == "manual"
    g = client.post("/api/kvkk/unmask", json={"text": r["masked_text"], "mapping_id": mid})
    assert g.status_code == 410 and g.json()["error"]["code"] == "mapping_expired"
    assert client.post("/api/kvkk/unmask", json={"text": "x", "mapping_id": "m_yok"}).status_code == 404


def test_api_data_and_validation(client):
    rows = [{"ad": "kayıt", "not": f"TCKN {TCKN}"}, {"not": f"{TCKN} tekrar"}]
    r = client.post("/api/kvkk/mask", json={"data": rows, "ttl_seconds": 120}).json()
    assert all("<TCKN_1>" in x["not"] for x in r["data"])
    back = client.post("/api/kvkk/unmask", json={"data": r["data"], "mapping_id": r["mapping_id"]}).json()
    assert back["data"] == rows
    assert (
        client.post("/api/kvkk/mask", json={"text": "a", "ttl_seconds": 5}).json()["error"]["code"]
        == "bad_ttl"
    )
    assert client.post("/api/kvkk/mask", json={}).json()["error"]["code"] == "bad_request"


def test_module_action_with_ttl_and_destroy(client):
    from aiplatform.api.routers import run as run_router

    run_router.installed_status = lambda mid: "installed"
    r = client.post("/api/modules/kvkk-kalkani/run/mask", json={"text": TEXT, "ttl_seconds": 300}).json()[
        "result"
    ]
    assert r["ttl_seconds"] <= 300 and r["expires_at"]
    d = client.post("/api/modules/kvkk-kalkani/run/destroy", json={"mapping_id": r["mapping_id"]}).json()[
        "result"
    ]
    assert d["state"] == "destroyed"
