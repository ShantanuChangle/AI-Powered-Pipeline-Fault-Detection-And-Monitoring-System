# Model Evaluation

## Overview

The AI-Based Pipeline Fault Detection and Monitoring System utilizes two Machine Learning models to analyze pipeline operating conditions.

- Fault Prediction Model
- Anomaly Detection Model

Both models work together to provide comprehensive pipeline health monitoring.

---

# 1. Fault Prediction Model

## Algorithm

Random Forest Classifier

## Objective

Predict whether the pipeline is operating under Normal or Fault conditions using historical SCADA sensor data.

## Input Features

- Pressure
- Flow Rate
- Temperature
- Valve Status
- Pump State
- Pump Speed
- Compressor State
- Energy Consumption
- Alarm Triggered

## Output

- Fault Prediction (Normal / Fault)
- Fault Probability

## Model Performance

| Metric | Value |
|----------|---------|
| Algorithm | Random Forest |
| Accuracy | ~94% |
| Problem Type | Binary Classification |

The Random Forest model demonstrated excellent prediction capability on unseen test data and was selected because of its robustness, high accuracy, and ability to handle structured industrial datasets.

---

# 2. Anomaly Detection Model

## Algorithm

Isolation Forest

## Objective

Identify abnormal pipeline operating behavior that may not necessarily correspond to known fault labels.

## Input Features

- Pressure
- Flow Rate
- Temperature
- Valve Status
- Pump State
- Pump Speed
- Compressor State
- Energy Consumption

## Output

- NORMAL
- ANOMALY DETECTED

## Why Isolation Forest?

Isolation Forest was selected because it performs unsupervised anomaly detection and can identify unusual operational patterns without requiring labeled anomaly data.

---

# 3. Risk Assessment

The system combines the outputs from both ML models and operational alerts to determine an overall risk level.

Possible outputs include:

- Low Risk
- Medium Risk
- High Risk

This enables operators to prioritize maintenance activities based on severity.

---

# 4. Pipeline Health Score

A custom health score between 0 and 100 is calculated.

Higher scores indicate healthy operating conditions, while lower scores indicate increasing operational risk.

---

# 5. AI Recommendation Engine

After Machine Learning inference, the prediction results are passed to a Local Large Language Model.

Model Used:

- Ollama
- Gemma 3:1B (Current Deployment)
- Qwen3:8B (Primary Model Used During Evaluation)

The LLM performs:

- Engineering reasoning
- Root cause analysis
- Risk explanation
- Maintenance recommendations

---

# Overall Performance

The integrated pipeline successfully combines:

- Machine Learning
- Anomaly Detection
- Risk Assessment
- Health Scoring
- Generative AI

to provide intelligent predictive maintenance recommendations for Oil & Gas pipeline monitoring.