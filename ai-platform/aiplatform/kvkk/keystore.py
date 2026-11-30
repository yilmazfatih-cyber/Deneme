"""Eşleme anahtar deposu — kripto-silme (crypto-shredding) için.

Her maskeleme eşlemesi kendine özel rastgele bir Fernet anahtarıyla şifrelenir. Anahtarlar platform
veritabanından AYRI bir dosyada (`data_dir/kvkk_anahtarlar.db`) tutulur. Eşleme süresi dolunca anahtar bu
dosyadan güvenli silmeyle (`PRAGMA secure_delete`) silinir: veritabanının daha önce alınmış yedeklerinde
şifreli içerik dursa bile çözülemez, çünkü anahtarı artık hiçbir yerde yoktur.

Yedekleme politikası: bu dosya YEDEKLENMEMELİDİR (veya yedeği eşleme süresinden kısa tutulmalıdır);
yedeklenirse kripto-silme yedeğin ömrü kadar gecikir. docs/KVKK.md'de açıklanır.
"""

from __future__ import annotations

import os
import sqlite3
import threading
from contextlib import closing
from pathlib import Path

from ..config import get_settings

_lock = threading.Lock()
_ready: set[str] = set()


def keystore_path() -> Path:
    return get_settings().data_dir / "kvkk_anahtarlar.db"


def _connect() -> sqlite3.Connection:
    path = keystore_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    conn = sqlite3.connect(str(path), timeout=10, isolation_level=None)
    conn.execute("PRAGMA secure_delete=ON")  # silinen sayfalar sıfırla üzerine yazılır
    conn.execute("PRAGMA journal_mode=DELETE")  # WAL dosyasında eski anahtar kopyası kalmasın
    if new:
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass
    key = str(path)
    if key not in _ready:
        with _lock:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS mapping_keys (mapping_id TEXT PRIMARY KEY, key BLOB NOT NULL)"
            )
            _ready.add(key)
    return conn


def put(mapping_id: str, key: bytes) -> None:
    with closing(_connect()) as c:
        c.execute("INSERT OR REPLACE INTO mapping_keys (mapping_id, key) VALUES (?, ?)", (mapping_id, key))


def get(mapping_id: str) -> bytes | None:
    with closing(_connect()) as c:
        row = c.execute("SELECT key FROM mapping_keys WHERE mapping_id = ?", (mapping_id,)).fetchone()
    return bytes(row[0]) if row else None


def shred(mapping_ids: list[str]) -> int:
    """Anahtarları güvenli siler; silinen anahtar sayısını döner."""
    if not mapping_ids:
        return 0
    with closing(_connect()) as c:
        n = 0
        for i in range(0, len(mapping_ids), 500):
            chunk = mapping_ids[i : i + 500]
            marks = ",".join("?" * len(chunk))  # yalnız "?" yer tutucuları; değerler parametre
            q = f"DELETE FROM mapping_keys WHERE mapping_id IN ({marks})"
            n += c.execute(q, chunk).rowcount
        return n


def count() -> int:
    with closing(_connect()) as c:
        return int(c.execute("SELECT COUNT(*) FROM mapping_keys").fetchone()[0])


def reset_cache() -> None:
    """Testlerde veri klasörü değişince tablo denetimini yeniden yaptırır."""
    _ready.clear()
