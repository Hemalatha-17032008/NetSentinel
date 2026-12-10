
import pandas as pd
import numpy as np
import joblib
import os

from sklearn.ensemble import IsolationForest

DATASET_PATH = "dataset/processed_dataset.csv"
MODEL_PATH = "models/isolation_forest_model.pkl"


def detect_anomalies():

    print("NETSENTINEL - ANOMALY DETECTION")
    print("--------------------------------")

    # Read only 5,000 records
    data = pd.read_csv(DATASET_PATH, nrows=5000)

    # Separate features
    X = data.drop(columns=["Label"])

    # Clean invalid values
    X = X.apply(pd.to_numeric, errors="coerce")
    X.replace([np.inf, -np.inf], np.nan, inplace=True)
    X.dropna(inplace=True)

    print("Records loaded:", len(X))

    # Train lightweight Isolation Forest
    model = IsolationForest(
        n_estimators=50,
        contamination=0.05,
        random_state=42,
        n_jobs=1
    )

    print("\nTraining Isolation Forest...")

    model.fit(X)

    # Detect unusual records
    predictions = model.predict(X)

    # Convert predictions:
    # 1 = Normal, -1 = Anomaly
    anomaly_count = (predictions == -1).sum()
    normal_count = (predictions == 1).sum()

    print("\nANOMALY DETECTION RESULTS")
    print("------------------------")
    print("Normal records:", normal_count)
    print("Anomalies detected:", anomaly_count)

    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH, compress=3)

    print("\nIsolation Forest model saved!")
    print("Location:", MODEL_PATH)


if __name__ == "__main__":
    detect_anomalies()
