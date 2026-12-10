
import pandas as pd
import numpy as np
import os
import glob

# Dataset locations
DATASET_PATH = "dataset"
OUTPUT_PATH = "dataset/processed_dataset.csv"

def preprocess_data():

    print("NETSENTINEL - DATA PREPROCESSING")
    print("--------------------------------")

    csv_files = [
    file for file in glob.glob(os.path.join(DATASET_PATH, "*.csv"))
    if os.path.basename(file) != "processed_dataset.csv"
]
    dataframes = []

    for file in csv_files:
        print("Loading:", os.path.basename(file))

        df = pd.read_csv(file, low_memory=False)

        # Clean column names
        df.columns = df.columns.str.strip()

        # Remove duplicate columns
        df = df.loc[:, ~df.columns.duplicated()]

        # Standardize labels
        df["Label"] = df["Label"].astype(str).str.strip()

        # Convert labels into binary values
        df["Label"] = df["Label"].apply(
            lambda x: 0 if x.upper() == "BENIGN" else 1
        )

        dataframes.append(df)

    # Combine all files
    data = pd.concat(dataframes, ignore_index=True)

    # Replace infinite values
    data.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Remove missing values
    
    data = data.dropna()

    # Save processed dataset
    data.to_csv(OUTPUT_PATH, index=False)

    print("\nPreprocessing completed!")
    print("Total records:", len(data))
    print("Normal traffic:", (data["Label"] == 0).sum())
    print("Malicious traffic:", (data["Label"] == 1).sum())
    print("Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    preprocess_data()
