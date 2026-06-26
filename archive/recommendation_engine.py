from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:8b",
    temperature=0
)

fault_prediction = 1

fault_probability = 1.0

anomaly_status = "ANOMALY DETECTED"

sensor_data = {
    "segment_id": 16,
    "pressure": 98.49,
    "flow_rate": 1.61,
    "temperature": 30.61,
    "valve_status": 2,
    "pump_state": 1,
    "pump_speed": 1368.7,
    "compressor_state": 1,
    "energy_consumption": 37.07,
    "alarm_triggered": 1
}

prompt = f"""
You are a Senior Oil & Gas Pipeline Reliability Engineer.

Analyze the pipeline condition using ONLY the provided sensor values and model outputs.

Fault Prediction:
{fault_prediction}

Fault Probability:
{fault_probability:.2%}

Anomaly Status:
{anomaly_status}

Sensor Readings:
{sensor_data}

Rules:

1. Use ONLY the provided sensor readings.
2. Do NOT assume abnormalities in sensors whose values are normal.
3. Do NOT mention corrosion, erosion, leaks, insulation failure, equipment damage, pipe rupture, or mechanical failure unless clearly supported by sensor data.
4. If evidence is insufficient, explicitly state:
   "Further inspection required."
5. Base your reasoning only on:
   - Pressure
   - Flow Rate
   - Temperature
   - Pump Speed
   - Energy Consumption
   - Valve Status
   - Pump State
   - Compressor State
6. Keep recommendations concise and practical.
7. Do not invent faults that are not observable from the sensor readings.
8. If Fault Prediction is NORMAL and Fault Probability is below 20%, do not classify the condition as High Risk unless critical operational alerts are present.
9. If sensor readings appear normal but Alarm Triggered = 1, suggest sensor validation or alarm verification before recommending maintenance.

Provide output in exactly this format:

1. Fault Summary

2. Possible Root Cause

3. Risk Level

4. Recommended Maintenance Action
"""

response = llm.invoke(prompt)

print("\n===== AI RECOMMENDATION =====\n")

print(response.content)