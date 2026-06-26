import pickle
import pandas as pd

from langchain_ollama import ChatOllama

# --------------------------
# Load Models
# --------------------------

with open("models/random_forest_without_alarm.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/isolation_forest.pkl", "rb") as f:
    if_model = pickle.load(f)

# --------------------------
# Sensor Input
# --------------------------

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

# --------------------------
# Random Forest Prediction
# --------------------------

fault_prediction = rf_model.predict(
    model_input
)[0]

fault_probability = rf_model.predict_proba(
    model_input
)[0][1]

# --------------------------
# Isolation Forest
# --------------------------

anomaly_prediction = if_model.predict(
    model_input
)[0]

anomaly_status = (
    "ANOMALY DETECTED"
    if anomaly_prediction == -1
    else "NORMAL"
)

# --------------------------
# LLM
# --------------------------

llm = ChatOllama(
    model="qwen3:8b",
    temperature=0
)

prompt = f"""
You are a senior Oil & Gas pipeline monitoring engineer.

Analyze the following information.

Fault Prediction: {fault_prediction}

Fault Probability: {fault_probability:.2%}

Anomaly Status: {anomaly_status}

Sensor Readings:

{sensor_data}

Provide:

1. Fault Summary

2. Possible Root Cause

3. Risk Level

4. Recommended Maintenance Action

Keep response concise and professional.
"""

response = llm.invoke(prompt)

# --------------------------
# Final Output
# --------------------------

print("\n============================")
print(" PIPELINE MONITORING RESULT ")
print("============================\n")

print(f"Fault Prediction : {fault_prediction}")

print(
    f"Fault Probability : {fault_probability:.2%}"
)

print(
    f"Anomaly Status : {anomaly_status}"
)

print("\n============================")
print(" RECOMMENDATIONS ")
print("============================\n")

print(response.content)