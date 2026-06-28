from sklearn.ensemble import IsolationForest
import joblib
import os

class HostAnomalyDetector:
    def __init__(self, contamination=0.01):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        
    def train(self, X):
        self.model.fit(X)
        
    def predict(self, X):
        # returns -1 for outliers and 1 for inliers.
        return self.model.predict(X)
        
    def save(self, path="backend/models/weights/isolation_forest.joblib"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(self.model, path)
        
    def load(self, path="backend/models/weights/isolation_forest.joblib"):
        if os.path.exists(path):
            self.model = joblib.load(path)
