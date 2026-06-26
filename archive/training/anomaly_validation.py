import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import confusion_matrix

# Load dataset
df = pd.read_csv("data/scada_pipeline.csv")

# Prepare features
X = df.drop(["timestamp", "event_type", "target"], axis=1)

# Train model
model = IsolationForest(
    contamination=0.1,
    random_state=42
)

model.fit(X)

# Predictions
pred = model.predict(X)

# Convert
pred = [1 if x == -1 else 0 for x in pred]

# Actual target
actual = df["target"]

print("Confusion Matrix:\n")
print(confusion_matrix(actual, pred))