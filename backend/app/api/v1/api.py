from fastapi import APIRouter
from app.api.v1.endpoints import scans, tools

api_router = APIRouter()
api_router.include_router(scans.router, prefix="/scans", tags=["scans"])
api_router.include_router(tools.router, prefix="/tools", tags=["tools"])
