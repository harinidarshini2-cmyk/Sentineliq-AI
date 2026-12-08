from pathlib import Path
import argparse
import sys
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from app.config import ROOT, FEATURES, MODEL_DIR

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/demo_network_events.csv")
    args = parser.parse_args()
    path = ROOT / args.data
    if not path.exists():
        print(f"Dataset not found: {path}")
        print("Run python scripts/generate_demo_data.py first.")
        sys.exit(1)
    df = pd.read_csv(path)
    required = FEATURES + ["label"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = df[required].dropna()
    # BENIGN/normal/0 become class 0; every other label becomes suspicious class 1.
    labels = df["label"].astype(str).str.upper()
    y = labels.map(lambda x: 0 if x in {"0", "BENIGN", "NORMAL"} else 1)
    X = df[FEATURES].apply(pd.to_numeric, errors="coerce").fillna(0).clip(lower=0)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    clf = RandomForestClassifier(
        n_estimators=250, max_depth=14, min_samples_leaf=2,
        class_weight="balanced", random_state=42, n_jobs=-1
    )
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    probs = clf.predict_proba(X_test)[:, list(clf.classes_).index(1)]
    print("\nClassification report (dataset-dependent):")
    print(classification_report(y_test, preds, target_names=["Likely benign", "Suspicious"], zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, preds))
    if y_test.nunique() == 2:
        print(f"ROC-AUC: {roc_auc_score(y_test, probs):.4f}")
    # Fit anomaly detector on training rows labelled benign only.
    benign_train = X_train[y_train == 0]
    if len(benign_train) < 10:
        raise ValueError("Need at least 10 benign training examples for Isolation Forest.")
    anomaly = IsolationForest(n_estimators=200, contamination="auto", random_state=42)
    anomaly.fit(benign_train)
    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(clf, MODEL_DIR / "classifier.joblib")
    joblib.dump(anomaly, MODEL_DIR / "anomaly.joblib")
    joblib.dump({"model_version": "rf-iforest-v1", "features": FEATURES}, MODEL_DIR / "metadata.joblib")
    print(f"\nSaved models to {MODEL_DIR}")

if __name__ == "__main__":
    main()
