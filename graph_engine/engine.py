import networkx as nx
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database.models import Node, Edge

class GraphEngine:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.is_loaded = False
        
    async def load_from_db(self, db: AsyncSession):
        self.graph.clear()
        
        # Load nodes
        result = await db.execute(select(Node))
        nodes = result.scalars().all()
        for node in nodes:
            self.graph.add_node(
                node.id, 
                node_type=node.node_type, 
                value=node.value, 
                properties=node.properties,
                risk_score=node.risk_score
            )
            
        # Load edges
        result = await db.execute(select(Edge))
        edges = result.scalars().all()
        for edge in edges:
            self.graph.add_edge(
                edge.source_id, 
                edge.target_id, 
                relationship_type=edge.relationship_type,
                weight=edge.weight,
                properties=edge.properties
            )
            
        self.is_loaded = True
        return {"nodes": self.graph.number_of_nodes(), "edges": self.graph.number_of_edges()}

    def get_subgraph_cytoscape(self, max_nodes: int = 500) -> Dict[str, Any]:
        """Format graph data for Cytoscape.js on the frontend"""
        elements = []
        
        # Add nodes (limit for performance)
        nodes_to_include = list(self.graph.nodes)[:max_nodes]
        for node_id in nodes_to_include:
            node_data = self.graph.nodes[node_id]
            elements.append({
                "data": {
                    "id": node_id,
                    "label": node_data.get("value", node_id),
                    "type": node_data.get("node_type", "Unknown"),
                    "risk_score": node_data.get("risk_score", 0)
                }
            })
            
        # Add edges
        for u, v, data in self.graph.edges(data=True):
            if u in nodes_to_include and v in nodes_to_include:
                elements.append({
                    "data": {
                        "source": u,
                        "target": v,
                        "label": data.get("relationship_type", "")
                    }
                })
                
        return elements

    def get_shortest_path(self, source_id: str, target_id: str):
        try:
            path = nx.shortest_path(self.graph, source=source_id, target=target_id)
            return path
        except nx.NetworkXNoPath:
            return None
        except nx.NodeNotFound:
            return None

graph_engine_instance = GraphEngine()
