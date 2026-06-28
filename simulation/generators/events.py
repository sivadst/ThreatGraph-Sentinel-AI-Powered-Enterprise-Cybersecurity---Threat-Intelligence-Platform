import random
from datetime import datetime, timedelta
from faker import Faker
from database.models import Event

fake = Faker()

SOURCES = ["Firewall", "Windows Event Log", "Linux Syslog", "EDR", "DNS", "Proxy", "Web Server", "Active Directory"]
EVENT_TYPES = ["Network Connection", "Process Creation", "File Access", "Login", "DNS Query", "HTTP Request"]
SEVERITIES = ["Low", "Medium", "High", "Critical"]

def random_date(start: datetime, end: datetime):
    return start + timedelta(seconds=random.randint(0, int((end - start).total_seconds())))

async def generate_benign_events(db, start_time: datetime, end_time: datetime, count: int = 1000):
    events = []
    
    internal_ips = [fake.ipv4_private() for _ in range(500)]
    external_ips = [fake.ipv4_public() for _ in range(1000)]
    usernames = [fake.user_name() for _ in range(200)]
    hostnames = [fake.hostname() for _ in range(300)]
    
    for i in range(count):
        source = random.choice(SOURCES)
        event_type = random.choice(EVENT_TYPES)
        
        # 95% low/info, 4% medium, 1% high for benign
        severity_roll = random.random()
        if severity_roll < 0.95:
            severity = "Low"
        elif severity_roll < 0.99:
            severity = "Medium"
        else:
            severity = "High"

        event = Event(
            timestamp=random_date(start_time, end_time),
            source=source,
            event_type=event_type,
            severity=severity,
            src_ip=random.choice(internal_ips) if random.random() > 0.2 else random.choice(external_ips),
            dst_ip=random.choice(external_ips) if random.random() > 0.4 else random.choice(internal_ips),
            src_port=random.randint(1024, 65535),
            dst_port=random.choice([80, 443, 53, 3389, 22, 445]),
            username=random.choice(usernames) if random.random() > 0.3 else None,
            hostname=random.choice(hostnames) if random.random() > 0.2 else None,
            risk_score=random.uniform(0.0, 30.0), # Low risk score for benign
            is_alert=False,
            raw_data={"message": fake.sentence()}
        )
        events.append(event)
        
        if len(events) >= 5000:
            db.add_all(events)
            await db.commit()
            events = []
            
    if events:
        db.add_all(events)
        await db.commit()
