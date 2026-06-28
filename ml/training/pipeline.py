import numpy as np
from ml.models.graphsage import GraphSAGEModel, save_graphsage
from ml.models.isolation_forest import HostAnomalyDetector
from ml.models.risk_scoring import RiskScorer
import os

def initialize_models():
    """
    Called once during startup to train (or dummy train) models and save them to backend/models/weights.
    """
    weights_dir = "backend/models/weights"
    os.makedirs(weights_dir, exist_ok=True)
    
    print("Training/Initializing AI Models...")
    
    # 1. GraphSAGE
    if not os.path.exists(os.path.join(weights_dir, "graphsage.pt")):
        print("Initializing GraphSAGE model...")
        # Placeholder training logic for GraphSAGE
        # In a real scenario, you'd pull actual subgraph features
        # Here we just init the model and save the untrained/default weights as a baseline
        model = GraphSAGEModel(in_channels=10, hidden_channels=32, out_channels=2)
        save_graphsage(model, os.path.join(weights_dir, "graphsage.pt"))
        
    # 2. Isolation Forest
    if not os.path.exists(os.path.join(weights_dir, "isolation_forest.joblib")):
        print("Training Isolation Forest anomaly detector...")
        if_model = HostAnomalyDetector(contamination=0.01)
        # Dummy data: 100 normal hosts, 2 anomalous
        X_normal = np.random.normal(loc=10, scale=2, size=(100, 5)) 
        X_anomalous = np.random.normal(loc=50, scale=10, size=(2, 5))
        X = np.vstack([X_normal, X_anomalous])
        if_model.train(X)
        if_model.save(os.path.join(weights_dir, "isolation_forest.joblib"))
        
    # 3. Risk Scorer (Random Forest)
    if not os.path.exists(os.path.join(weights_dir, "risk_scorer.joblib")):
        print("Training Risk Scorer model...")
        rs_model = RiskScorer()
        # Dummy data: features and target risk score
        X = np.random.rand(200, 4) * 100
        # Simple non-linear relationship for dummy data
        y = (X[:, 0] * 0.4 + X[:, 1] * 0.3 + X[:, 2] * 0.2 + X[:, 3] * 0.1)
        rs_model.train(X, y)
        rs_model.save(os.path.join(weights_dir, "risk_scorer.joblib"))

    print("AI Models initialization complete.")

if __name__ == "__main__":
    initialize_models()
