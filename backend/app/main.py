from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.middleware.rate_limit import InMemoryRateLimitMiddleware
from app.routers import admin_management, analytics, health

settings = get_settings()

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.admin_cors_origins.split(",") if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(InMemoryRateLimitMiddleware)

app.include_router(health.router)
app.include_router(analytics.router, prefix="/api/v1")
app.include_router(admin_management.router, prefix="/api/v1")
