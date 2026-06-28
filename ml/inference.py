from ml.models.graphsage import load_graphsage
from ml.models.isolation_forest import HostAnomalyDetector
from ml.models.dbscan import AlertDeduplicator
from ml.models.risk_scoring import RiskScorer
from ml.models.mitre_mapper import MitreMapper
import os

class AILifecycleManager:
    def __init__(self):
        self.weights_dir = "backend/models/weights"
        
        self.graphsage = None
        self.isolation_forest = HostAnomalyDetector()
        self.dbscan = AlertDeduplicator()
        self.risk_scorer = RiskScorer()
        self.mitre_mapper = MitreMapper(ollama_url=os.environ.get("OLLAMA_URL", "http://localhost:11434"))
        
        self.load_models()
        
    def load_models(self):
        try:
            self.graphsage = load_graphsage(10, 32, 2, path=f"{self.weights_dir}/graphsage.pt")
            self.isolation_forest.load(path=f"{self.weights_dir}/isolation_forest.joblib")
            self.risk_scorer.load(path=f"{self.weights_dir}/risk_scorer.joblib")
            print("Successfully loaded AI models from disk.")
        except Exception as e:
            print(f"Error loading models (they might not be trained yet): {e}")

    # Inference Wrappers
    def detect_anomalous_host(self, features):
        return self.isolation_forest.predict(features)
        
    def deduplicate_alerts(self, features):
        return self.dbscan.deduplicate(features)
        
    def calculate_risk(self, features):
        return self.risk_scorer.predict(features)
        
    def map_mitre(self, text):
        return self.mitre_mapper.map_event(text)

ai_manager = AILifecycleManager()
