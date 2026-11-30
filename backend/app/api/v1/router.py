from fastapi import APIRouter

from app.api.v1 import ai, auth, bp, heroes, pool, teams

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(teams.router)
api_router.include_router(heroes.router)
api_router.include_router(pool.router)
api_router.include_router(bp.router)
api_router.include_router(ai.router)
