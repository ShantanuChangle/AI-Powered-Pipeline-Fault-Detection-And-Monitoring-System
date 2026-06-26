import pandas as pd

df = pd.read_csv("data/scada_pipeline.csv")

# Remove timestamp
df.drop("timestamp", axis=1, inplace=True)

# Convert event_type into numbers
df = pd.get_dummies(df, columns=["event_type"])

print(df.head())

print(df.shape)