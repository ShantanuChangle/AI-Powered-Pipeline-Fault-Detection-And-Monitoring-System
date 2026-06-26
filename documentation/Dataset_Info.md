# Dataset Information

## Dataset Name

SCADA Pipeline Monitoring Dataset

## Source

Kaggle

## Domain

Oil & Gas Pipeline Monitoring

---

# About SCADA

SCADA stands for **Supervisory Control and Data Acquisition**.

It is an industrial control system used to monitor and control critical infrastructure such as:

- Oil Pipelines
- Natural Gas Pipelines
- Water Distribution Systems
- Power Generation Plants

SCADA continuously collects sensor data from field devices and transmits it to control centers for monitoring and operational decision-making.

---

# Dataset Purpose

The dataset represents pipeline operating conditions under different scenarios.

It was used to develop Machine Learning models capable of:

- Fault Prediction
- Anomaly Detection
- Risk Assessment
- Pipeline Health Monitoring

---

# Features Used

| Feature | Description |
|----------|-------------|
| Segment ID | Pipeline Segment Identifier |
| Pressure | Pipeline Pressure |
| Flow Rate | Fluid Flow Rate |
| Temperature | Pipeline Temperature |
| Valve Status | Valve Operating State |
| Pump State | Pump Operating Status |
| Pump Speed | Pump RPM |
| Compressor State | Compressor Status |
| Energy Consumption | Power Consumption |
| Alarm Triggered | SCADA Alarm Status |
| Target | Fault Label |

---

# Data Preprocessing

The following preprocessing steps were performed:

- Data Validation
- Feature Selection
- Feature Separation for ML Models
- Training-Test Split
- Model Serialization

---

# Usage

The dataset was used to train:

- Random Forest Classifier
- Isolation Forest Anomaly Detection Model

The trained models were serialized into `.pkl` files for deployment within the Streamlit application.