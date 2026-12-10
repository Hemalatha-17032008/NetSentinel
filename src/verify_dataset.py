
import pandas as pd

file_path = "dataset/processed_dataset.csv"

print("NETSENTINEL - DATASET VERIFICATION")
print("----------------------------------")

df = pd.read_csv(file_path, nrows=5)

print("\nDataset loaded successfully!")
print("\nNumber of columns:", len(df.columns))

print("\nColumn names:")
for column in df.columns:
    print(column)

print("\nFirst 5 records:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum().sum())
