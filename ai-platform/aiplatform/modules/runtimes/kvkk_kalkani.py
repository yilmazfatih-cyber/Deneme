"""N12 KVKK Kalkanı — maskeleme / geri açma / tarama (kvkk paketini çağırır)."""

from __future__ import annotations

import asyncio

from ...kvkk.mask import MappingExpired, destroy, mapping_info
from ...kvkk.mask import mask as kvkk_mask_fn
from ...kvkk.mask import scan as kvkk_scan_fn
from ...kvkk.mask import unmask as kvkk_unmask_fn
from ..base import register
from ._common import BaseRuntime, ModuleError, RunContext, note, require


@register("kvkk-kalkani")
class KvkkKalkani(BaseRuntime):
    async def do_mask(self, payload: dict, ctx: RunContext) -> dict:
        require(payload, "text")
        try:
            r = await asyncio.to_thread(
                kvkk_mask_fn,
                str(payload["text"]),
                payload.get("entities"),
                mapping_id=payload.get("mapping_id"),
                ttl_seconds=payload.get("ttl_seconds"),
                created_by=ctx.user,
            )
        except (MappingExpired, ValueError) as e:
            raise ModuleError(str(e).strip("'\"")) from e
        note(ctx, masked=r.count, **r.meta)
        return {
            "masked_text": r.masked_text,
            "mapping_id": r.mapping_id,
            "findings": r.findings,
            "expires_at": r.meta.get("expires_at"),
            "ttl_seconds": r.meta.get("ttl_seconds"),
        }

    async def do_unmask(self, payload: dict, ctx: RunContext) -> dict:
        require(payload, "text", "mapping_id")
        try:
            text = await asyncio.to_thread(kvkk_unmask_fn, str(payload["text"]), str(payload["mapping_id"]))
        except KeyError as e:  # MappingExpired da KeyError'dur
            raise ModuleError(str(e).strip("'\"")) from e
        return {"text": text}

    async def do_destroy(self, payload: dict, ctx: RunContext) -> dict:
        require(payload, "mapping_id")
        mid = str(payload["mapping_id"])
        if await asyncio.to_thread(mapping_info, mid) is None:
            raise ModuleError(f"Eşleme bulunamadı: {mid}")
        await asyncio.to_thread(destroy, [mid], "manual")
        return await asyncio.to_thread(mapping_info, mid)

    async def do_scan(self, payload: dict, ctx: RunContext) -> dict:
        require(payload, "text")
        r = await asyncio.to_thread(kvkk_scan_fn, str(payload["text"]), payload.get("entities"))
        note(ctx, **r["meta"])
        return {"findings": r["findings"]}

    async def health(self) -> dict:
        from ...kvkk.recognizers import PRESIDIO_AVAILABLE, ner_available

        return {
            "module": self.module_id,
            "ready": True,
            "rules": "presidio" if PRESIDIO_AVAILABLE else "yerleşik",
            "ner": "etkin" if ner_available() else "devre dışı",
        }
