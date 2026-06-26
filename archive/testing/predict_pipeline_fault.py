import pickle
import pandas as pd

# Load Models
with open("models/random_forest_without_alarm.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/isolation_forest.pkl", "rb") as f:
    if_model = pickle.load(f)

# Sample Sensor Input
sensor_data = {
    "segment_id": [16],
    "pressure": [98.49],
    "flow_rate": [1.61],
    "temperature": [30.61],
    "valve_status": [2],
    "pump_state": [1],
    "pump_speed": [1368.7],
    "compressor_state": [1],
    "energy_consumption": [37.07],
    "alarm_triggered": [1]
}

input_df = pd.DataFrame(sensor_data)

model_input = input_df.drop(
    "alarm_triggered",
    axis=1
)

# Random Forest Prediction
fault_prediction = rf_model.predict(model_input)[0]

fault_probability = rf_model.predict_proba(model_input)[0][1]

# Isolation Forest Prediction
anomaly_prediction = if_model.predict(model_input)[0]

print("\n--- Prediction Results ---")

print(f"Fault Prediction: {fault_prediction}")

print(f"Fault Probability: {fault_probability:.2%}")

if anomaly_prediction == -1:
    print("Anomaly Status: ANOMALY DETECTED")
else:
    print("Anomaly Status: NORMAL")