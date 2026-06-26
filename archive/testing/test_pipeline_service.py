import pandas as pd

from pipeline_service import (
    predict_fault,
    detect_anomaly,
    generate_recommendation
)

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

fault_prediction, fault_probability = predict_fault(
    input_df
)

anomaly_status = detect_anomaly(
    input_df
)

recommendation = generate_recommendation(
    sensor_data,
    fault_prediction,
    fault_probability,
    anomaly_status
)

print("\nFault Prediction:", fault_prediction)

print(
    "\nFault Probability:",
    f"{fault_probability:.2%}"
)

print(
    "\nAnomaly Status:",
    anomaly_status
)

print("\nRecommendation:\n")

print(recommendation)