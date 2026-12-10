
import pandas as pd
import os
from collections import Counter

dataset_path = "dataset"

files = [
    f for f in os.listdir(dataset_path)
    if f.lower().endswith(".csv")
]

print("NETSENTINEL - TRAFFIC LABEL ANALYSIS")
print("------------------------------------")

for file in files:
    file_path = os.path.join(dataset_path, file)

    print("\nFile:", file)

    # Read the header first
    header = pd.read_csv(file_path, nrows=0, encoding="utf-8-sig")

    # Find Label even if it contains extra spaces
    label_column = next(
        (col for col in header.columns if col.strip() == "Label"),
        None
    )

    if label_column is None:
        print("Label column not found. Skipping this file.")
        print("Available columns:", list(header.columns)[-5:])
        continue

    counts = Counter()

    # Read data in smaller chunks
    for chunk in pd.read_csv(
        file_path,
        usecols=[label_column],
        chunksize=100000,
        encoding="utf-8-sig"
    ):
        labels = chunk[label_column].astype(str).str.strip()
        counts.update(labels.value_counts().to_dict())

    for label, count in counts.items():
        print(f"{label}: {count:,}")

print("\nDataset label analysis completed!")
