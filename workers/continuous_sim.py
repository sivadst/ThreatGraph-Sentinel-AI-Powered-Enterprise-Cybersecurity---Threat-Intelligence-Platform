import asyncio
import os
import sys
from datetime import datetime, timedelta
import random

sys.path.insert(0, "/app")

from database.models import Event
from simulation.database import AsyncSessionLocal
from simulation.generators.events import EVENT_TYPES, SOURCES

async def continuous_simulation():
    print("Starting continuous simulation worker...")
    
    while True:
        async with AsyncSessionLocal() as db:
            # Generate a small batch of events every few seconds to simulate live traffic
            events = []
            now = datetime.utcnow()
            
            # Mostly benign traffic
            for _ in range(random.randint(5, 20)):
                events.append(
                    Event(
                        timestamp=now - timedelta(seconds=random.randint(0, 5)),
                        source=random.choice(SOURCES),
                        event_type=random.choice(EVENT_TYPES),
                        severity="Low",
                        src_ip=f"10.0.{random.randint(0,255)}.{random.randint(1,254)}",
                        dst_ip=f"192.168.1.{random.randint(1,254)}",
                        risk_score=random.uniform(0.0, 10.0),
                        is_alert=False,
                        raw_data={"message": "Continuous benign traffic"}
                    )
                )
                
            # Occasionally inject something suspicious
            if random.random() < 0.05:
                events.append(
                    Event(
                        timestamp=now,
                        source="Firewall",
                        event_type="Network Connection",
                        severity="High",
                        src_ip=f"10.0.{random.randint(0,255)}.{random.randint(1,254)}",
                        dst_ip="185.15.22.10", # Simulated bad IP
                        mitre_tactic="Command and Control",
                        mitre_technique="T1071",
                        risk_score=85.0,
                        is_alert=True,
                        raw_data={"message": "Suspicious outbound connection"}
                    )
                )
                
            db.add_all(events)
            await db.commit()
            
        # Sleep for a bit before generating the next batch
        await asyncio.sleep(random.uniform(1.0, 3.0))

if __name__ == "__main__":
    asyncio.run(continuous_simulation())
