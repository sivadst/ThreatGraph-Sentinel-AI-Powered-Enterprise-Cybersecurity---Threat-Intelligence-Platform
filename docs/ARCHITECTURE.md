# ThreatGraph Sentinel Architecture

## Overview
ThreatGraph Sentinel is an enterprise-grade AI-powered network threat intelligence platform. It ingests synthetic enterprise telemetry and builds a real-time attack graph.

## Components
- **Frontend**: Next.js 15, React 19, Tailwind CSS, shadcn/ui.
- **Backend**: FastAPI, AsyncIO, Pydantic, SQLAlchemy 2.
- **Database**: PostgreSQL 16 (Relational/Hybrid Graph Storage).
- **Graph Engine**: NetworkX loaded dynamically in memory from Postgres snapshots.
- **AI Modules**: PyTorch Geometric (GraphSAGE), scikit-learn (Isolation Forest, DBSCAN, Random Forest).
- **Simulation**: Background workers simulating 100k+ events/day across 12 APT campaigns.
