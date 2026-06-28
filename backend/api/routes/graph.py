from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.api.deps import get_db, get_current_user
from database.models import User
from graph_engine.engine import graph_engine_instance

router = APIRouter()

@router.post("/reload")
async def reload_graph(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    stats = await graph_engine_instance.load_from_db(db)
    return {"message": "Graph loaded successfully", "stats": stats}

@router.get("/cytoscape")
async def get_cytoscape_data(
    max_nodes: int = 500,
    current_user: User = Depends(get_current_user)
):
    if not graph_engine_instance.is_loaded:
        raise HTTPException(status_code=400, detail="Graph not loaded in memory. Call /reload first.")
        
    elements = graph_engine_instance.get_subgraph_cytoscape(max_nodes)
    return elements

@router.get("/path")
async def get_path(
    source: str,
    target: str,
    current_user: User = Depends(get_current_user)
):
    if not graph_engine_instance.is_loaded:
        raise HTTPException(status_code=400, detail="Graph not loaded in memory. Call /reload first.")
        
    path = graph_engine_instance.get_shortest_path(source, target)
    if not path:
        raise HTTPException(status_code=404, detail="No path found between nodes")
        
    return {"path": path}
