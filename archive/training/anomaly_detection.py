import pandas as pd

from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("data/scada_pipeline.csv")

# Remove non-numeric columns
df = df.drop(["timestamp", "event_type"], axis=1)

# Remove target column
X = df.drop("target", axis=1)

# Train Isolation Forest
model = IsolationForest(
    contamination=0.1,
    random_state=42
)

model.fit(X)

# Predict anomalies
predictions = model.predict(X)

# Convert output
df["anomaly"] = predictions

# Count anomalies
print(df["anomaly"].value_counts())

# Show anomaly rows
anomalies = df[df["anomaly"] == -1]

print("\nTotal Anomalies:")
print(len(anomalies))

print("\nSample Anomalies:")
print(anomalies.head())