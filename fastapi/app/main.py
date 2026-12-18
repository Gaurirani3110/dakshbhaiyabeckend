"""FastAPI app wiring. This file is already complete for the task.

It mounts /health and the /api routes, and turns HTTP errors and validation
errors into JSON responses with an "error" key.
"""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.routes import admin_routes, auth_routes

app = FastAPI(title="Ujjwalit Auth API (FastAPI)", version="1.0.0")


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    # HTTPException(status_code=401, detail="...") becomes {"error": "..."}.
    return JSONResponse(status_code=exc.status_code, content={"error": str(exc.detail)})


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Missing fields or wrong JSON types automatically return 422.
    return JSONResponse(status_code=422, content={"error": "Validation failed"})


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth_routes.router, prefix="/api/auth", tags=["auth"])
app.include_router(admin_routes.router, prefix="/api/admin", tags=["admin"])
