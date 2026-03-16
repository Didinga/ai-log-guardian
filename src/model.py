from sklearn.ensemble import IsolationForest
import pandas as pd

class AnomalyDetector:
    def __init__(self, contamination=0.05):
        # contamination = kolik % dat očekáváme, že jsou anomálie
        self.model = IsolationForest(contamination=contamination, random_state=42)

    def train(self, features):
        """Naučí model, co je 'normální'."""
        self.model.fit(features)

    def detect(self, features):
        """Vrátí předpověď: 1 (OK), -1 (Anomálie)."""
        return self.model.predict(features)

    def get_scores(self, features):
        """Vrátí skóre anomálie (čím nižší, tím divnější)."""
        return self.model.decision_function(features)
