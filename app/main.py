from fastapi import FastAPI

from app.core.config import get_settings

settings = get_settings()


def create_app():
    app: FastAPI = FastAPI(title=settings.app_name, version=settings.app_version)

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    return app
