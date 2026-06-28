from fastapi import APIRouter
from backend.api.routes import auth, events, graph, incidents, ioc, ai

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(events.router, prefix="/events", tags=["events"])
api_router.include_router(graph.router, prefix="/graph", tags=["graph"])
api_router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
api_router.include_router(ioc.router, prefix="/ioc", tags=["ioc"])
api_router.include_router(ai.router, prefix="/ai", tags=["ai"])
