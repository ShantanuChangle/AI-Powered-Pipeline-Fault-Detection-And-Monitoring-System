import pickle
import pandas as pd

from langchain_ollama import ChatOllama

# --------------------------------
# Load Models Once
# --------------------------------

with open("models/random_forest_without_alarm.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/isolation_forest.pkl", "rb") as f:
    if_model = pickle.load(f)

# --------------------------------
# Load LLM Once
# --------------------------------

llm = ChatOllama(
    model="qwen3:8b",
    # model="gemma3:1b",
    temperature=0
)

# --------------------------------
# Fault Prediction
# --------------------------------

# def predict_fault(input_df):

#     prediction = rf_model.predict(input_df)[0]

#     probability = rf_model.predict_proba(
#         input_df
#     )[0][1]

#     return prediction, probability

def predict_fault(input_df):

    rf_input = input_df.copy()

    # Remove alarm_triggered for no-alarm model
    if "alarm_triggered" in rf_input.columns:

        rf_input = rf_input.drop(
            "alarm_triggered",
            axis=1
        )

    prediction = rf_model.predict(
        rf_input
    )[0]

    probability = rf_model.predict_proba(
        rf_input
    )[0][1]

    return prediction, probability


# --------------------------------
# Anomaly Detection
# --------------------------------

# def detect_anomaly(input_df):

#     result = if_model.predict(input_df)[0]

#     if result == -1:
#         return "ANOMALY DETECTED"

#     return "NORMAL"

def detect_anomaly(input_df):

    anomaly_df = input_df.copy()

    if "alarm_triggered" in anomaly_df.columns:

        anomaly_df = anomaly_df.drop(
            "alarm_triggered",
            axis=1
        )

    result = if_model.predict(
        anomaly_df
    )[0]

    if result == -1:

        return "ANOMALY DETECTED"

    return "NORMAL"

# --------------------------------
# RISK Calculation
# --------------------------------

def calculate_risk_level(
    fault_probability,
    anomaly_status,
    alerts
):

    critical_found = False

    for alert in alerts:

        if "CRITICAL" in alert:

            critical_found = True
            break

    # Highest Priority
    if critical_found:
        return "HIGH"

    # High ML Confidence
    if fault_probability >= 0.80:
        return "HIGH"

    # Anomaly Detected
    if anomaly_status == "ANOMALY DETECTED":

        if fault_probability >= 0.40:
            return "HIGH"

        return "MEDIUM"

    # Medium ML Risk
    if fault_probability >= 0.40:
        return "MEDIUM"

    return "LOW"

# --------------------------------
# Health Score Calculator
# --------------------------------

def calculate_health_score(
    fault_probability,
    anomaly_status
):

    score = 100

    # Reduce score based on fault probability
    score -= int(fault_probability * 70)

    # Additional penalty for anomaly
    if anomaly_status == "ANOMALY DETECTED":
        score -= 20

    # Keep within bounds
    score = max(0, min(score, 100))

    return score


# ----------------------
# Alert/Critical Condition Checks
# ----------------------

def check_critical_conditions(
    pressure,
    flow_rate,
    temperature,
    valve_status,
    pump_state,
    pump_speed,
    compressor_state,
    energy_consumption,
    alarm_triggered
):

    alerts = []

    if pressure > 120:
        alerts.append(
            "🔴 CRITICAL: Excessive pipeline pressure detected."
        )

    elif pressure > 100:
        alerts.append(
            "🟡 WARNING: Pressure is above normal operating range."
        )

    if flow_rate <= 0:
        alerts.append(
            "🔴 CRITICAL: Extremely low or no flow rate detected."
        )

    elif flow_rate < 1:
        alerts.append(
            "🟡 WARNING: Flow rate below expected operating range."
        )

    if temperature > 80:
        alerts.append(
            "🔴 CRITICAL: High pipeline temperature detected."
        )

    elif temperature > 50:
        alerts.append(
            "🟡 WARNING: Elevated pipeline temperature detected."
        )

    if valve_status >= 3 or valve_status < 0:
        alerts.append(
            "🟡 WARNING: Valve status indicates possible restriction or abnormal condition."
        )

    if pump_state == 0:
        alerts.append(
            "🟡 WARNING: Pump is currently inactive."
        )

    if pump_speed > 1700:
        alerts.append(
            "🔴 CRITICAL: Pump speed exceeds expected operating range."
        )

    elif pump_speed > 1500:
        alerts.append(
            "🟡 WARNING: Pump speed is unusually high."
        )

    if compressor_state == 0:
        alerts.append(
            "🟡 WARNING: Compressor is inactive."
        )

    if energy_consumption > 50:
        alerts.append(
            "🔴 CRITICAL: Excessive energy consumption detected."
        )

    elif energy_consumption > 40:
        alerts.append(
            "🟡 WARNING: Energy consumption is above normal range."
        )
    
    if alarm_triggered == 1:
        alerts.append(
            "🔴 ALERT: SCADA Alarm has been triggered."
        )

    return alerts

# --------------------------------
# GenAI Recommendation
# --------------------------------

def generate_recommendation(
    sensor_data,
    fault_prediction,
    fault_probability,
    anomaly_status,
    alerts
):

    prompt = f"""
You are a Senior Oil & Gas Pipeline Reliability Engineer with 20 years of field experience.

Analyze the pipeline condition using the sensor readings, ML prediction, anomaly detection results, and operational alerts.

Fault Prediction:
{fault_prediction}

Fault Probability:
{fault_probability:.2%}

Anomaly Status:
{anomaly_status}

Operational Alerts:
{alerts}

Reference Operating Ranges (for interpretation only):

Pressure: 65 - 90
Flow Rate: 3 - 6
Temperature: 28 - 40
Pump Speed: 1100 - 1500
Energy Consumption: 10 - 35

When analyzing sensor data, compare values against these operating ranges before identifying abnormalities.

Sensor Readings:
{sensor_data}

Instructions:

1. Analyze relationships between sensor values instead of evaluating each value independently.
2. Infer the most likely operational issue based on sensor patterns.
3. Use engineering reasoning similar to a real pipeline reliability engineer.
4. If pressure is high and flow rate is low, consider blockage, valve restriction, or flow obstruction.
5. If energy consumption and pump speed are unusually high, consider equipment overload or inefficiency.
6. If temperature is unusually high, consider thermal stress, overheating, or cooling issues.
7. If Alarm Triggered is active but sensor values are normal, recommend alarm validation and sensor verification.
8. Do not claim corrosion, pipe rupture, leaks, or mechanical damage unless sensor data strongly supports such conclusions.
9. If multiple root causes are possible, list the most likely cause first.
10. Recommendations should be practical, specific, and actionable.

Provide output in exactly this format:

1. Fault Summary
- Explain what was detected.

2. Possible Root Cause
- Explain the most likely reason.
- Mention alternative possibilities if applicable.

3. Risk Level
- Explain why the situation is Low, Medium, or High Risk.

4. Recommended Maintenance Action
- Give detailed actions that field engineers should perform.
- Mention inspection points, validation steps, and monitoring recommendations.
"""
    response = llm.invoke(prompt)

    return response.content