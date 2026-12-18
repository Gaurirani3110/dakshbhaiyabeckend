"""FastAPI app wiring. This file is already complete for the task.

It mounts /health and the /api routes, and turns HTTP errors and validation
errors into JSON responses with an "error" key.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.routes import admin_routes, auth_routes
from app.config.database import init_db
from app.fixed.error_handlers import install_error_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Ujjwalit Auth API (FastAPI)", version="1.0.0", lifespan=lifespan)
install_error_handlers(app)


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth_routes.router, prefix="/api/auth", tags=["auth"])
app.include_router(admin_routes.router, prefix="/api/admin", tags=["admin"])
