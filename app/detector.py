from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from app.config import MODEL_DIR, FEATURES

class ModelNotTrainedError(RuntimeError):
    pass

class ThreatDetector:
    def __init__(self):
        self.classifier = None
        self.anomaly_model = None
        self.metadata = {}
        self.load()

    def load(self):
        clf_path = MODEL_DIR / "classifier.joblib"
        anomaly_path = MODEL_DIR / "anomaly.joblib"
        meta_path = MODEL_DIR / "metadata.joblib"
        if clf_path.exists() and anomaly_path.exists():
            self.classifier = joblib.load(clf_path)
            self.anomaly_model = joblib.load(anomaly_path)
            self.metadata = joblib.load(meta_path) if meta_path.exists() else {}

    def ready(self):
        return self.classifier is not None and self.anomaly_model is not None

    def analyze(self, event: dict):
        if not self.ready():
            raise ModelNotTrainedError("Models are missing. Run: python scripts/train_model.py")
        row = pd.DataFrame([{k: float(event.get(k, 0)) for k in FEATURES}], columns=FEATURES)
        probabilities = self.classifier.predict_proba(row)[0]
        classes = list(self.classifier.classes_)
        suspicious_index = classes.index(1) if 1 in classes else len(classes) - 1
        threat_probability = float(probabilities[suspicious_index])
        prediction = int(self.classifier.predict(row)[0])
        anomaly_raw = float(self.anomaly_model.decision_function(row)[0])
        # Convert the Isolation Forest decision score into a bounded, intuitive anomaly score.
        anomaly_score = float(np.clip(0.5 - anomaly_raw, 0, 1))
        risk_score = round(100 * (0.65 * threat_probability + 0.35 * anomaly_score), 1)
        if risk_score >= 70:
            severity = "High"
        elif risk_score >= 40:
            severity = "Medium"
        else:
            severity = "Low"
        return {
            "prediction": "Suspicious" if prediction == 1 else "Likely benign",
            "threat_probability": round(threat_probability, 4),
            "anomaly_score": round(anomaly_score, 4),
            "risk_score": risk_score,
            "severity": severity,
            "model_version": self.metadata.get("model_version", "local-demo-v1"),
            "features_used": FEATURES
        }
