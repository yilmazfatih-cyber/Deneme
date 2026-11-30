"""FastAPI uygulaması — kontrol düzlemi + modül çalıştırma + OpenAI uyumlu geçit.

Yönlendirici dosyaları ayrı paketlerce yazılır; burada yalnız bir araya getirilir:
  system, catalog, modules, jobs   → aiplatform/api/routers/{system,catalog,modules,jobs}.py   (çekirdek)
  run, gateway, kvkk                → aiplatform/api/routers/{run,gateway,kvkk}.py                   (modüller + KVKK)
  erp, audit, approvals, demo       → aiplatform/api/routers/{erp,audit,approvals,demo}.py      (ERP entegrasyonu + Demo ERP)
Statik yönetim arayüzü: aiplatform/web/ → "/"
"""

from __future__ import annotations

import asyncio
import importlib
import logging
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from ..config import get_settings
from ..db import init_db

log = logging.getLogger("aiplatform")

ROUTERS = [
    "aiplatform.api.routers.system",
    "aiplatform.api.routers.catalog",
    "aiplatform.api.routers.modules",
    "aiplatform.api.routers.jobs",
    "aiplatform.api.routers.run",
    "aiplatform.api.routers.gateway",
    "aiplatform.api.routers.kvkk",
    "aiplatform.api.routers.erp",
    "aiplatform.api.routers.audit",
    "aiplatform.api.routers.approvals",
    "aiplatform.api.routers.demo",
    "aiplatform.api.routers.auth",
]

# Modül çalışma zamanlarının kayıt olması için içe aktarılır (her biri @register kullanır)
RUNTIME_PACKAGES = ["aiplatform.modules.runtimes"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    settings.ensure_dirs()
    init_db()
    try:  # yarım işleri kurtar, kayıtlı LLM motor adresini yükle, ölmüş llama-server'ı yeniden başlat
        from ..installer.installer import bootstrap

        bootstrap()
    except Exception as e:  # noqa: BLE001 — kurulum paketi eksikse platform yine de açılır
        log.warning("kurulum durumu yüklenemedi: %s", e)
    for pkg in RUNTIME_PACKAGES:
        try:
            importlib.import_module(pkg)
        except ModuleNotFoundError as e:
            log.warning("çalışma zamanı paketi yüklenemedi: %s (%s)", pkg, e)
    if os.environ.get("AIP_NO_WARMUP") != "1":  # KVKK NER modelini arka planda ısıt (testlerde kapalı)
        try:
            import threading

            from ..kvkk.recognizers import warm_up_ner

            threading.Thread(target=warm_up_ner, name="aip-ner-warmup", daemon=True).start()
        except Exception as e:  # noqa: BLE001
            log.warning("NER ısınması başlatılamadı: %s", e)
    sweeper = asyncio.create_task(_mask_sweeper(settings.mask_sweep_seconds))
    log.info("aiplatform %s rolünde %s:%s", settings.role, settings.host, settings.port)
    try:
        yield
    finally:
        sweeper.cancel()


async def _mask_sweeper(interval: int) -> None:
    """Süresi dolan maskeleme eşlemelerini düzenli imha eder (geri açmaya gelmeyenler de süresinde yok olur)."""
    from ..kvkk.mask import destroy_expired

    while True:
        try:
            n = await asyncio.to_thread(destroy_expired)
            if n:
                log.info("KVKK süpürücü: %d eşleme imha edildi", n)
        except Exception as e:  # noqa: BLE001 — süpürücü platformu düşürmemeli
            log.warning("KVKK süpürücü çalışmadı: %s", e)
        await asyncio.sleep(interval)


def create_app() -> FastAPI:
    app = FastAPI(
        title="Yerel AI Platformu",
        version="0.1.0",
        description="ERP'ye eklenti olarak çalışan, modül modül kurulan, KVKK uyumlu yerel yapay zekâ platformu",
        lifespan=lifespan,
    )
    # Kimlik: /api ve /v1 isteklerinde oturum/anahtar doğrulama + rol denetimi (auth/policy.py)
    from ..auth.middleware import AuthMiddleware

    app.add_middleware(AuthMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # ERP arayüzü farklı kaynaktan çağırabilir; üretimde daraltın
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Sözleşme: tüm hatalar {"error": {"code", "message", "hint"}} biçiminde döner
    @app.exception_handler(HTTPException)
    async def _http_error(_, exc: HTTPException):
        detail = exc.detail
        if isinstance(detail, dict) and "error" in detail:
            return JSONResponse(status_code=exc.status_code, content=detail)
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": f"http_{exc.status_code}", "message": str(detail), "hint": None}},
        )

    @app.exception_handler(RequestValidationError)
    async def _validation_error(_, exc: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "code": "validation_error",
                    "message": "İstek gövdesi veya parametreler şemaya uymuyor",
                    "hint": "; ".join(
                        f"{'.'.join(str(x) for x in e.get('loc', []))}: {e.get('msg')}"
                        for e in exc.errors()[:5]
                    ),
                }
            },
        )

    for mod in ROUTERS:
        try:
            m = importlib.import_module(mod)
        except ModuleNotFoundError as e:
            log.warning("yönlendirici eksik: %s (%s)", mod, e)
            continue
        app.include_router(m.router)

    web_dir = Path(__file__).resolve().parents[1] / "web"
    if web_dir.exists():
        app.mount("/", StaticFiles(directory=str(web_dir), html=True), name="web")
    return app


app = create_app()
