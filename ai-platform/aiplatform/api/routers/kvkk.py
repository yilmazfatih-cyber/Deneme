"""KVKK Kalkanı kısa yolları: maskele / geri aç / tara / süreli eşlemeler / imha.

Süreli anonimleştirme: `POST /api/kvkk/mask` gövdesinde `ttl_seconds` (ör. 3600). Süre dolunca eşleme imha
edilir ve geri açma 410 `mapping_expired` döner. `text` yerine `data` (kayıt listesi / JSON) verilirse bütün
metinler tek eşlemeyle maskelenir.
"""

from __future__ import annotations

import asyncio
from typing import Any

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from ...kvkk.audit import audit_call
from ...kvkk.audit import purge_expired as purge_audit
from ...kvkk.mask import MappingExpired
from ...kvkk.mask import destroy as km_destroy
from ...kvkk.mask import list_mappings as km_list
from ...kvkk.mask import mapping_info as km_info
from ...kvkk.mask import mask as kvkk_mask_fn
from ...kvkk.mask import mask_data as km_mask_data
from ...kvkk.mask import purge_expired as kvkk_purge
from ...kvkk.mask import scan as kvkk_scan_fn
from ...kvkk.mask import unmask as kvkk_unmask_fn
from ...kvkk.mask import unmask_data as km_unmask_data

router = APIRouter(prefix="/api/kvkk", tags=["KVKK Kalkanı"])


class MaskBody(BaseModel):
    text: str | None = Field(default=None, description="Maskelenecek metin (ya da data)")
    data: Any = Field(
        default=None, description="Kayıt listesi / JSON: bütün metinler tek eşlemeyle maskelenir"
    )
    entities: list[str] | None = None
    mapping_id: str | None = Field(
        default=None, description="Verilirse var olan (süresi dolmamış) eşleme genişletilir"
    )
    threshold: float = 0.5
    ttl_seconds: int | None = Field(
        default=None,
        description="Eşlemenin ömrü (sn, en az 60). Süre dolunca eşleme imha edilir, geri açılamaz",
    )


class UnmaskBody(BaseModel):
    text: str | None = None
    data: Any = None
    mapping_id: str


class ScanBody(BaseModel):
    text: str
    entities: list[str] | None = None
    threshold: float = 0.5
    include_text: bool = False


def _user(request: Request) -> str:
    return (request.headers.get("x-aip-user") or request.headers.get("x-user") or "anonim")[:128]


def _error(status: int, code: str, message: str, hint: str | None = None) -> JSONResponse:
    return JSONResponse(
        status_code=status, content={"error": {"code": code, "message": message, "hint": hint}}
    )


def _expired(e: MappingExpired) -> JSONResponse:
    return JSONResponse(
        status_code=410,
        content={
            "error": {
                "code": "mapping_expired",
                "message": str(e),
                "hint": "Eşleme kalıcı olarak imha edildi; takma adların kime ait olduğu artık bulunamaz.",
            },
            "mapping_id": e.mapping_id,
            "expires_at": e.expires_at.isoformat(timespec="seconds") + "Z" if e.expires_at else None,
            "destroyed_at": e.destroyed_at.isoformat(timespec="seconds") + "Z" if e.destroyed_at else None,
        },
    )


@router.post("/mask")
async def mask_text(body: MaskBody, request: Request):
    if (body.text is None) == (body.data is None):
        return _error(400, "bad_request", "'text' veya 'data' alanlarından yalnız biri verilmeli")
    user = _user(request)
    try:
        async with audit_call(
            user, "kvkk-kalkani", "mask", body.text if body.text is not None else str(body.data)
        ) as rec:
            if body.text is not None:
                r = (
                    await asyncio.to_thread(
                        kvkk_mask_fn,
                        body.text,
                        body.entities,
                        mapping_id=body.mapping_id,
                        threshold=body.threshold,
                        ttl_seconds=body.ttl_seconds,
                        created_by=user,
                    )
                ).to_dict()
            else:
                r = await asyncio.to_thread(
                    km_mask_data,
                    body.data,
                    body.entities,
                    mapping_id=body.mapping_id,
                    threshold=body.threshold,
                    ttl_seconds=body.ttl_seconds,
                    created_by=user,
                )
            rec.masked_entities = len(r["findings"])
    except MappingExpired as e:
        return _expired(e)
    except ValueError as e:
        return _error(400, "bad_ttl", str(e), "ttl_seconds: 60 ile AIP_MASK_MAX_TTL_SECONDS arasında")
    return r


@router.post("/unmask")
async def unmask_text(body: UnmaskBody, request: Request):
    if (body.text is None) == (body.data is None):
        return _error(400, "bad_request", "'text' veya 'data' alanlarından yalnız biri verilmeli")
    try:
        async with audit_call(_user(request), "kvkk-kalkani", "unmask", body.text or str(body.data)):
            if body.text is not None:
                out = {"text": await asyncio.to_thread(kvkk_unmask_fn, body.text, body.mapping_id)}
            else:
                out = {"data": await asyncio.to_thread(km_unmask_data, body.data, body.mapping_id)}
    except MappingExpired as e:
        return _expired(e)
    except KeyError:
        return _error(
            404,
            "mapping_not_found",
            "Eşleme bulunamadı",
            "Metni yeniden maskeleyin: POST /api/kvkk/mask",
        )
    info = await asyncio.to_thread(km_info, body.mapping_id)
    out["remaining_seconds"] = info["remaining_seconds"] if info else None
    return out


@router.get("/mappings")
async def mappings(include_destroyed: bool = False, limit: int = 200):
    """Eşlemelerin durumu (yalnız sayılar ve süreler; özgün değer yok). Yönetici."""
    items = await asyncio.to_thread(km_list, include_destroyed, max(1, min(limit, 1000)))
    return {"items": items}


@router.get("/mappings/{mapping_id}")
async def mapping_status(mapping_id: str):
    info = await asyncio.to_thread(km_info, mapping_id)
    if info is None:
        return _error(404, "mapping_not_found", "Eşleme bulunamadı")
    return info


@router.delete("/mappings/{mapping_id}")
async def mapping_destroy(mapping_id: str, request: Request):
    """Süreyi beklemeden imha eder: anahtar güvenli silinir, geri açma artık mümkün değildir."""
    info = await asyncio.to_thread(km_info, mapping_id)
    if info is None:
        return _error(404, "mapping_not_found", "Eşleme bulunamadı")
    async with audit_call(_user(request), "kvkk-kalkani", "imha"):
        await asyncio.to_thread(km_destroy, [mapping_id], "manual")
    return await asyncio.to_thread(km_info, mapping_id)


@router.post("/scan")
async def scan_text(body: ScanBody, request: Request):
    async with audit_call(_user(request), "kvkk-kalkani", "scan", body.text) as rec:
        r = await asyncio.to_thread(kvkk_scan_fn, body.text, body.entities, body.threshold, body.include_text)
        rec.masked_entities = len(r["findings"])
    return r


@router.post("/purge")
async def purge(request: Request):
    """Saklama süresi (AIP_AUDIT_RETENTION_DAYS) dolan eşlemeleri ve denetim kayıtlarını siler."""
    async with audit_call(_user(request), "kvkk-kalkani", "purge"):
        mappings = await asyncio.to_thread(kvkk_purge)
        audits = await asyncio.to_thread(purge_audit)
    return {"mappings_deleted": mappings, "audit_deleted": audits}
