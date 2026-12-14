import os
import random
import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.analyzer import analyze_text
from app.models import TextRequest


SERVICE_SECRET_ENV = "WOBBLE_SERVICE_SECRET"
UNAUTHORIZED_RESPONSE = {"detail": "Unauthorized"}


def _require_service_secret() -> str:
    secret = os.getenv(SERVICE_SECRET_ENV)
    if not secret:
        raise RuntimeError(f"{SERVICE_SECRET_ENV} must be set and non-empty")
    return secret


class ServiceAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path == "/health":
            return await call_next(request)

        expected = request.app.state.service_secret
        supplied = request.headers.get("X-Pocket-Service-Key")
        if (
            not expected
            or supplied is None
            or not secrets.compare_digest(expected.encode("utf-8"), supplied.encode("utf-8"))
        ):
            return JSONResponse(UNAUTHORIZED_RESPONSE, status_code=401)

        return await call_next(request)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.service_secret = _require_service_secret()
    yield


WOBBLE_MESSAGES = [
    "what do you want",
    "i was busy doing nothing",
    "oh. it's you.",
    "you could have just said hi",
    "yes?",
    "i'm wobbling. give me a second.",
    "congratulations. you found the useless endpoint.",
    "please stop poking me",
    "200 OK. emotionally? debatable.",
    "request received. personality not included.",
    "hello from the part of the API nobody asked for",
    "I could analyze your text, but you came here instead.",
    "this is not a bug. i'm just like this.",
]


def root():
    return {"message": "Hello...this is wobble. I received your signal."}


def health():
    return {"status": "ok"}


def analyze(request: TextRequest):
    return analyze_text(request.text)


def wobble():
    return {"message": random.choice(WOBBLE_MESSAGES)}


def create_app() -> FastAPI:
    production = os.getenv("ENVIRONMENT", "").lower() == "production"
    application = FastAPI(
        title="Wobble",
        version="0.1.0",
        description="An API for analyzing text and calculating useful writing statistics.",
        docs_url=None if production else "/docs",
        redoc_url=None if production else "/redoc",
        openapi_url=None if production else "/openapi.json",
        lifespan=lifespan,
    )
    application.add_middleware(ServiceAuthMiddleware)
    application.add_api_route("/", root, methods=["GET"])
    application.add_api_route("/health", health, methods=["GET"])
    application.add_api_route("/analyze", analyze, methods=["POST"])
    application.add_api_route("/wobble", wobble, methods=["GET"])
    return application


app = create_app()
