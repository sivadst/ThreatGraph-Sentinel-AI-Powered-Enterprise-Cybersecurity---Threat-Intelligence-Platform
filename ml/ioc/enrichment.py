import json
import os

# Simulated local offline IOC dataset for IP and domain enrichment
IOC_DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "ioc_db.json")

class IOCEnrichmentService:
    def __init__(self):
        self.iocs = {}
        self._load_data()

    def _load_data(self):
        try:
            if os.path.exists(IOC_DATA_PATH):
                with open(IOC_DATA_PATH, "r") as f:
                    self.iocs = json.load(f)
            else:
                # Provide some basic built-in known bad indicators if file not present
                self.iocs = {
                    "185.15.22.10": {"type": "ip", "threat_actor": "APT28", "confidence": "high"},
                    "91.228.166.47": {"type": "ip", "threat_actor": "Lazarus", "confidence": "high"},
                    "evil-c2-domain.com": {"type": "domain", "threat_actor": "Cozy Bear", "confidence": "medium"},
                    "150430200": {"type": "file_hash", "threat_actor": "Ransomware_Conti", "confidence": "high"}
                }
                # Create directory if it doesn't exist
                os.makedirs(os.path.dirname(IOC_DATA_PATH), exist_ok=True)
                with open(IOC_DATA_PATH, "w") as f:
                    json.dump(self.iocs, f)
        except Exception as e:
            print(f"Failed to load IOC data: {e}")

    def enrich(self, value: str, indicator_type: str) -> dict:
        """
        Check if the value exists in our local IOC database.
        Optionally could connect to OTX if internet is available, 
        but defaults to offline operation.
        """
        if value in self.iocs:
            return {
                "known_malicious": True,
                "details": self.iocs[value]
            }
            
        return {
            "known_malicious": False,
            "details": None
        }

ioc_service = IOCEnrichmentService()
