import random
from datetime import datetime, timedelta
from faker import Faker
from database.models import Event

fake = Faker()

CAMPAIGNS = [
    "APT28", "Lazarus", "Cozy Bear", "Ransomware_Conti", 
    "Insider_Threat_Data_Theft", "Credential_Stuffing_Botnet",
    "Supply_Chain_Compromise", "Cryptojacking_Worm",
    "DDoS_Extortion", "Spearphishing_Malware",
    "Zero_Day_Exploit_Exchange", "Lateral_Movement_WMI"
]

def random_date(start: datetime, end: datetime):
    return start + timedelta(seconds=random.randint(0, int((end - start).total_seconds())))

async def generate_apt_campaigns(db, start_time: datetime, end_time: datetime):
    # Generates specific sequences of events mapped to MITRE ATT&CK for 12 campaigns
    
    events = []
    
    for campaign_name in CAMPAIGNS:
        # Each campaign gets a dedicated target host and user
        target_ip = fake.ipv4_private()
        attacker_ip = fake.ipv4_public()
        target_user = fake.user_name()
        target_host = fake.hostname()
        
        campaign_start = random_date(start_time, end_time - timedelta(hours=4))
        
        # 1. Initial Access
        events.append(Event(
            timestamp=campaign_start,
            source="Email Gateway",
            event_type="Email Received",
            severity="Medium",
            src_ip=attacker_ip,
            dst_ip=target_ip,
            username=target_user,
            hostname=target_host,
            mitre_tactic="Initial Access",
            mitre_technique="T1566 - Phishing",
            campaign=campaign_name,
            risk_score=60.0,
            is_alert=True,
            raw_data={"subject": "Urgent Invoice", "attachment": "invoice.pdf.exe"}
        ))
        
        # 2. Execution
        events.append(Event(
            timestamp=campaign_start + timedelta(minutes=random.randint(1, 15)),
            source="EDR",
            event_type="Process Creation",
            severity="High",
            src_ip=target_ip,
            username=target_user,
            hostname=target_host,
            process_name="cmd.exe",
            file_hash=fake.sha256(),
            mitre_tactic="Execution",
            mitre_technique="T1059 - Command and Scripting Interpreter",
            campaign=campaign_name,
            risk_score=85.0,
            is_alert=True,
            raw_data={"command_line": "cmd.exe /c powershell.exe -w hidden -enc JABz...="}
        ))
        
        # 3. Persistence / Privilege Escalation
        events.append(Event(
            timestamp=campaign_start + timedelta(minutes=random.randint(20, 60)),
            source="Windows Event Log",
            event_type="Service Creation",
            severity="Critical",
            hostname=target_host,
            username="SYSTEM",
            process_name="services.exe",
            mitre_tactic="Persistence",
            mitre_technique="T1543 - Create or Modify System Process",
            campaign=campaign_name,
            risk_score=95.0,
            is_alert=True,
            raw_data={"service_name": "WindowsUpdateSvc_Temp"}
        ))
        
        # 4. Command and Control
        events.append(Event(
            timestamp=campaign_start + timedelta(minutes=random.randint(65, 120)),
            source="Firewall",
            event_type="Network Connection",
            severity="High",
            src_ip=target_ip,
            dst_ip=attacker_ip,
            src_port=random.randint(10000, 60000),
            dst_port=443,
            hostname=target_host,
            mitre_tactic="Command and Control",
            mitre_technique="T1071 - Application Layer Protocol",
            campaign=campaign_name,
            risk_score=90.0,
            is_alert=True,
            raw_data={"bytes_out": 5432, "bytes_in": 12054}
        ))
        
        # 5. Exfiltration / Impact
        events.append(Event(
            timestamp=campaign_start + timedelta(minutes=random.randint(130, 240)),
            source="Proxy",
            event_type="Large Data Transfer",
            severity="Critical",
            src_ip=target_ip,
            dst_ip=attacker_ip,
            username=target_user,
            hostname=target_host,
            mitre_tactic="Exfiltration",
            mitre_technique="T1041 - Exfiltration Over C2 Channel",
            campaign=campaign_name,
            risk_score=99.0,
            is_alert=True,
            raw_data={"bytes_out": 150430200}
        ))

    db.add_all(events)
    await db.commit()
