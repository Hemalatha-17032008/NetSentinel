
import pandas as pd
import joblib
import numpy as np

RF_MODEL_PATH = "models/random_forest_model.pkl"
IF_MODEL_PATH = "models/isolation_forest_model.pkl"


def analyze_traffic():

    print("NETSENTINEL - THREAT ANALYSIS")
    print("-----------------------------")

    # Load saved models
    rf_model = joblib.load(RF_MODEL_PATH)
    if_model = joblib.load(IF_MODEL_PATH)

    # Read only 5 sample records
    data = pd.read_csv(
        "dataset/processed_dataset.csv",
        nrows=5
    )

    X = data.drop(columns=["Label"])

    X = X.apply(pd.to_numeric, errors="coerce")
    X.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Keep only valid records
    X = X.dropna()

    if X.empty:
        print("No valid records available.")
        return

    # Random Forest predictions
    rf_predictions = rf_model.predict(X)

    # Isolation Forest predictions
    if_predictions = if_model.predict(X)

    print("\nTRAFFIC ANALYSIS RESULTS")
    print("------------------------")

    for i in range(len(X)):

        print(f"\nTraffic Record {i + 1}")

        if rf_predictions[i] == 1:
            print("Random Forest: MALICIOUS")
        else:
            print("Random Forest: NORMAL")

        if if_predictions[i] == -1:
            print("Isolation Forest: ANOMALY")
        else:
            print("Isolation Forest: NORMAL")

        if rf_predictions[i] == 1:
            print("Threat Assessment: HIGH RISK")
        elif if_predictions[i] == -1:
            print("Threat Assessment: REVIEW REQUIRED")
        else:
            print("Threat Assessment: LOW RISK")


if __name__ == "__main__":
    analyze_traffic()

