from sklearn.ensemble import RandomForestRegressor
import joblib
import os

class RiskScorer:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        
    def train(self, X, y):
        """
        X: features (e.g., event type freq, alert count, asset criticality)
        y: risk score (0-100)
        """
        self.model.fit(X, y)
        
    def predict(self, X):
        return self.model.predict(X)
        
    def save(self, path="backend/models/weights/risk_scorer.joblib"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(self.model, path)
        
    def load(self, path="backend/models/weights/risk_scorer.joblib"):
        if os.path.exists(path):
            self.model = joblib.load(path)
