import pandas as pd
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("data/scada_pipeline.csv")

# ------------------------
# RANDOM FOREST
# ------------------------

rf_df = df.drop(["timestamp", "event_type"], axis=1)

X_rf = rf_df.drop(
    ["target", "alarm_triggered"],
    axis=1
)

y_rf = rf_df["target"]

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_rf, y_rf)

with open("models/random_forest_without_alarm.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("Random Forest Saved")

# ------------------------
# ISOLATION FOREST
# ------------------------

X_if = df.drop(
    [
        "timestamp",
        "event_type",
        "target",
        "alarm_triggered"
    ],
    axis=1
)

if_model = IsolationForest(
    contamination=0.1,
    random_state=42
)

if_model.fit(X_if)

with open("models/isolation_forest.pkl", "wb") as f:
    pickle.dump(if_model, f)

print("Isolation Forest Saved")