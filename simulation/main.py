import sys
sys.path.insert(0, "/app")
import asyncio
import os
import sys
from datetime import datetime, timedelta

# Add parent directory to path to import backend models
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from database.models import User, RoleEnum
from simulation.database import AsyncSessionLocal
from simulation.generators.events import generate_benign_events
from simulation.generators.campaigns import generate_apt_campaigns
from backend.core.security import get_password_hash
from sqlalchemy import select

async def seed_admin(db):
    result = await db.execute(select(User).filter(User.username == "admin"))
    admin_user = result.scalars().first()
    
    if not admin_user:
        print("Seeding admin user...")
        hashed_password = get_password_hash("admin123")
        admin_user = User(
            username="admin",
            hashed_password=hashed_password,
            role=RoleEnum.ADMIN
        )
        db.add(admin_user)
        await db.commit()
        print("Admin user created (admin / admin123). Please change in production.")

async def run_one_time_simulation():
    async with AsyncSessionLocal() as db:
        await seed_admin(db)
        
        # Check if events already exist to avoid re-running one-time simulation
        from database.models import Event
        result = await db.execute(select(Event).limit(1))
        if result.scalars().first():
            print("Database already seeded with events. Skipping one-time simulation.")
            return

        print("Starting one-time synthetic telemetry generation...")
        
        # Generate last 24 hours of data
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(days=1)
        
        # Generate benign events (approx 100k)
        print("Generating benign events...")
        await generate_benign_events(db, start_time, end_time, count=90000)
        
        # Generate 12 APT campaigns
        print("Generating APT campaigns...")
        await generate_apt_campaigns(db, start_time, end_time)
        
        print("One-time simulation complete!")

if __name__ == "__main__":
    asyncio.run(run_one_time_simulation())
