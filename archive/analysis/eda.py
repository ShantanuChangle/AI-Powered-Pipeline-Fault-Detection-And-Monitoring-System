import pandas as pd

df = pd.read_csv("data/scada_pipeline.csv")

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTarget Distribution:")
print(df["target"].value_counts())

print("\nEvent Types:")
print(df["event_type"].value_counts())