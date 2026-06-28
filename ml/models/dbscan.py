from sklearn.cluster import DBSCAN
import numpy as np

class AlertDeduplicator:
    def __init__(self, eps=0.5, min_samples=2):
        self.model = DBSCAN(eps=eps, min_samples=min_samples)
        
    def deduplicate(self, features):
        """
        Takes in a matrix of alert features (e.g., embeddings, scaled time diffs)
        Returns cluster labels. Alerts with the same cluster label (>=0) are duplicates.
        -1 indicates noise (unique alerts).
        """
        if len(features) == 0:
            return []
        
        labels = self.model.fit_predict(features)
        return labels.tolist()
