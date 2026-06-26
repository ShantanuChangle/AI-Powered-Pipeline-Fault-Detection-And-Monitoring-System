# 1. Executive Summary :

The AI-Based Pipeline Fault Detection and Monitoring System is a Proof of Concept (PoC) developed to demonstrate how Artificial Intelligence (AI), Machine Learning (ML), Anomaly Detection, and Generative AI can enhance traditional pipeline monitoring systems used in the Oil & Gas industry.

Traditional pipeline monitoring primarily relies on Supervisory Control and Data Acquisition (SCADA) systems. While SCADA systems are effective at collecting and displaying operational data, they are largely reactive in nature. Operators are generally alerted only after predefined thresholds are exceeded, which may result in delayed response to developing operational issues.

The objective of this PoC is to transform pipeline monitoring from a reactive approach to a predictive and intelligent approach. The solution combines:

Random Forest-based fault prediction
Isolation Forest-based anomaly detection
Rule-based operational alert generation
Pipeline health scoring
Risk assessment
AI-generated maintenance recommendations using a Large Language Model (LLM)

The system continuously evaluates pipeline sensor inputs such as pressure, flow rate, temperature, pump speed, compressor status, valve status, and energy consumption to determine the overall health of the pipeline.

The final solution provides:

Early fault prediction
Operational anomaly detection
Pipeline health monitoring
Risk classification
Engineering-style maintenance recommendations

This approach can help organizations reduce unplanned downtime, improve operational safety, optimize maintenance activities, and improve asset reliability.

# 2. Problem Statement :

Oil and Gas companies operate extensive pipeline networks responsible for transporting crude oil, natural gas, refined petroleum products, and other hydrocarbons across large geographical regions.

Pipeline infrastructure is generally categorized into three major segments:

Upstream

Upstream operations involve exploration and production activities.

Pipelines in this segment are responsible for transporting crude oil and natural gas from production wells to processing facilities.

Common challenges include:

Pressure fluctuations
Flow instability
Equipment failures
Harsh environmental conditions
Midstream

Midstream operations focus on transportation and storage.

This segment includes:

Long-distance transmission pipelines
Compressor stations
Pumping stations
Storage terminals

Common challenges include:

Pipeline blockages
Flow restrictions
Compressor failures
Pressure buildup
Operational inefficiencies
Downstream

Downstream operations involve refining and distribution of petroleum products.

Pipelines transport products such as:

Gasoline
Diesel
Aviation fuel
Petrochemicals

Common challenges include:

Product contamination
Equipment degradation
Flow inconsistencies
Distribution disruptions
Existing Challenges

Traditional SCADA systems primarily rely on threshold-based monitoring.

For example:

Pressure > 90 psi → Alarm
Temperature > 75°C → Alarm
Flow Rate < Threshold → Alarm

Although these alarms provide operational visibility, they have several limitations:

Reactive Monitoring

The system reacts only after abnormal conditions have already occurred.

Lack of Predictive Insights

Operators cannot easily identify faults before operational thresholds are crossed.

Limited Root Cause Analysis

SCADA systems provide raw sensor readings but generally do not explain why a fault may be occurring.

High Dependency on Human Expertise

Engineers must manually analyze sensor patterns to determine possible causes.

Inefficient Maintenance Planning

Maintenance is often scheduled based on alarms rather than predictive indicators.

As a result, organizations may experience:

Increased downtime
Equipment damage
Reduced operational efficiency
Increased maintenance costs
Safety risks


# 3. Business Objective :

The primary goal of this project is to develop an intelligent pipeline monitoring solution capable of predicting potential failures before they become critical operational problems.

The system is designed to support engineers by combining machine learning predictions with AI-generated engineering recommendations.

The key business objectives are:

**1. Early Fault Prediction**

Predict faults before critical failure occurs.

Instead of waiting for alarms to trigger, the system proactively evaluates operational patterns and predicts the probability of failure.

**2. Anomaly Detection**

Identify unusual operational behavior even when no fault labels are available.

This helps detect previously unseen operational conditions that may require attention.

**3. Improve Operational Reliability**

Provide continuous visibility into pipeline health and risk conditions.

This helps operators take corrective action before failures impact production.

**4. Reduce Maintenance Cost**

Move from reactive maintenance toward predictive maintenance.

Benefits include:

Fewer emergency repairs
Reduced downtime
Better resource planning

**5. Improve Safety**

Early detection of abnormal operating conditions helps reduce safety risks associated with:

Pressure buildup
Equipment overload
Flow restrictions
Operational anomalies

**6. AI-Assisted Decision Support**

Generate engineering-style maintenance recommendations that assist operators in understanding:

What happened
Why it happened
What should be done next

# 4. SCADA Overview :

What is SCADA?

SCADA stands for:
Supervisory Control and Data Acquisition

SCADA is an industrial monitoring and control system used across industries such as:

Oil & Gas
Power Generation
Water Treatment
Manufacturing
Utilities

SCADA enables centralized monitoring and control of geographically distributed assets.

SCADA Architecture

A typical SCADA system consists of the following components:

Sensors

Sensors collect real-time operational measurements such as:

Pressure
Temperature
Flow Rate
Vibration
Energy Consumption
PLC (Programmable Logic Controller)

PLCs process sensor inputs and execute predefined control logic.

Example:

If pressure exceeds a threshold:

Trigger an alarm
Close a valve
Shut down a pump
RTU (Remote Terminal Unit)

RTUs collect data from remote field locations and transmit it to the control center.

Communication Network

Data is transmitted through:

Fiber optics
Cellular networks
Radio communication
Satellite communication
SCADA Control Center

The central monitoring station where operators:

View real-time data
Monitor alarms
Analyze trends
Control equipment
Historian Database

Stores historical operational data for analysis and reporting.

Historical data is extremely valuable for machine learning applications because it enables identification of operational patterns and fault behavior.

Why SCADA Alone Is Not Enough

Although SCADA provides excellent operational visibility, it does not inherently provide:

Predictive analytics
Anomaly detection
Root cause analysis
Maintenance recommendations

This gap is where Artificial Intelligence and Machine Learning provide significant value.

# 5. Dataset Selection and Dataset Details
Dataset Source

The dataset used for this project was obtained from Kaggle.

Dataset Category:

SCADA Pipeline Monitoring Dataset

The dataset simulates industrial pipeline monitoring conditions using sensor readings commonly found in Oil & Gas operations.

Dataset Features

The dataset contains the following features:

Feature	Description
segment_id	Pipeline segment identifier
pressure	Pipeline pressure
flow_rate	Fluid flow rate
temperature	Pipeline temperature
valve_status	Valve operating state
pump_state	Pump operating status
pump_speed	Pump rotational speed
compressor_state	Compressor operating status
energy_consumption	Power usage
alarm_triggered	SCADA alarm indicator
target	Fault label
Target Variable

The target column represents pipeline condition:

0 → Normal

Pipeline operating normally.

1 → Fault

Pipeline operating under abnormal or fault conditions.

Why This Dataset Was Selected

Several factors influenced the dataset selection:

Industrial Relevance

The features closely resemble actual SCADA measurements collected from pipeline systems.

Availability of Fault Labels

The dataset contains fault labels required for supervised machine learning.

Suitability for Anomaly Detection

The dataset also supports unsupervised anomaly detection techniques.

Sufficient Feature Diversity

The dataset includes both process variables and equipment operational variables.

This allows the model to learn relationships between:

Pressure
Flow Rate
Temperature
Equipment Status
Energy Consumption
Dataset Suitability for the PoC

The dataset is well suited for demonstrating:

Fault prediction
Anomaly detection
Risk assessment
Health scoring
AI-generated recommendations

Although it is not a live industrial dataset, it provides sufficient realism for validating the feasibility of an AI-powered pipeline monitoring solution.

6. Data Preprocessing
Introduction

Raw datasets are rarely suitable for direct use in Machine Learning models. Before training the models, several preprocessing steps were performed to ensure that the data was clean, relevant, and suitable for learning meaningful operational patterns.

The objective of preprocessing was to:

Improve model accuracy
Remove unnecessary information
Reduce noise
Prevent data leakage
Ensure consistency across training and prediction pipelines
Step 1: Dataset Loading

The dataset was loaded using the Pandas library.

import pandas as pd

df = pd.read_csv("pipeline_dataset.csv")

Pandas was selected because it provides efficient tools for:

Reading datasets
Data cleaning
Feature manipulation
Statistical analysis
Step 2: Dataset Inspection

Before model development, the dataset was examined to understand:

Number of records
Number of features
Data types
Missing values
Target distribution

Typical checks included:

df.info()

df.describe()

df.isnull().sum()

This step helps identify:

Missing values
Incorrect data types
Abnormal feature distributions
Step 3: Feature Selection

The dataset contained both operational and status-related variables.

The following features were selected:

pressure
flow_rate
temperature
valve_status
pump_state
pump_speed
compressor_state
energy_consumption

Initially, the feature:

alarm_triggered

was also included.

However, it was later removed due to information leakage, which is explained in Chapter 7.

Step 4: Target Variable Selection

The target column represents fault status.

0 = Normal

1 = Fault

The target variable was separated from the input features.

Example:

X = df.drop("target", axis=1)

y = df["target"]
Step 5: Train-Test Split

The dataset was divided into:

80% Training Data

20% Testing Data

Implementation:

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
Why 80-20 Split?

The 80-20 split is widely used because it provides:

Sufficient Training Data

The model learns from a larger portion of the dataset.

Reliable Testing Data

The remaining 20% provides an unbiased evaluation.

Balanced Trade-Off

Neither training nor testing data becomes excessively small.

Step 6: Data Consistency

The same feature structure was maintained during:

Training
Testing
Streamlit Predictions

This ensures:

Training Features
=
Prediction Features

which prevents model errors during deployment.

Importance of Data Preprocessing

Without proper preprocessing:

Models learn incorrect patterns
Accuracy decreases
Prediction quality deteriorates
Deployment becomes unreliable

Therefore preprocessing was a critical step in the overall solution.

# 7. Feature Engineering :

Introduction

Feature Engineering is the process of selecting and transforming features that provide meaningful information to Machine Learning models.

Although the dataset already contained useful features, an important engineering decision was required regarding the:

alarm_triggered

feature.

Initial Approach

During the initial training phase, the following features were used:

pressure
flow_rate
temperature
valve_status
pump_state
pump_speed
compressor_state
energy_consumption
alarm_triggered

The model achieved good accuracy.

However, deeper analysis revealed a problem.

Problem: Information Leakage

The SCADA alarm is typically triggered after abnormal conditions are already detected.

Therefore:

Alarm → Often Indicates Existing Fault

rather than:

Alarm → Predicts Future Fault

The model started learning:

alarm_triggered = 1

→ fault

instead of learning actual operational behavior.

Why This Is Dangerous

Suppose:

Pressure = High

Flow Rate = Low

Alarm = 0

The model may fail to identify risk because it learned to depend on alarms rather than sensor relationships.

This creates poor real-world performance.

Solution Implemented

The feature:

alarm_triggered

was removed from both:

Random Forest Training

and

Isolation Forest Training
Benefits Achieved
Improved Generalization

The model now learns operational behavior rather than alarm status.

Better Predictive Capability

The model can predict faults before alarms occur.

Realistic Deployment

The system behaves more like a predictive maintenance solution rather than an alarm interpreter.

Final Training Features
pressure
flow_rate
temperature
valve_status
pump_state
pump_speed
compressor_state
energy_consumption
Use of Alarm Triggered

Although removed from model training, it is still used in:

Operational Alerts

Example:

ALERT:
SCADA Alarm Triggered
Risk Assessment
AI Recommendations

This preserves operational visibility without introducing data leakage.

# 8. Random Forest Architecture :

Introduction

Random Forest is a supervised Machine Learning algorithm based on an ensemble of Decision Trees.

It was selected as the primary fault prediction model.

Why Random Forest?

Pipeline sensor data is:

Tabular
Non-linear
Multivariate

Random Forest performs exceptionally well on such datasets.

Decision Tree Concept

A Decision Tree makes decisions through a sequence of rules.

Example:

Pressure > 90

↓

Flow Rate < 3

↓

Fault
Limitation of Single Decision Trees

A single tree may:

Overfit data
Learn noise
Produce unstable predictions
Random Forest Solution

Random Forest creates:

Many Decision Trees

and combines their predictions.

Example:

Tree 1 → Fault

Tree 2 → Fault

Tree 3 → Normal

Tree 4 → Fault

Tree 5 → Fault

Majority Vote:

FAULT
Training Parameters
RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
Advantages
High Accuracy

Excellent performance on tabular datasets.

Robustness

Less sensitive to noise.

Feature Importance

Provides visibility into important operational variables.

Easy Deployment

Lightweight and production-friendly.

Role in the POC

Random Forest predicts:

Normal

or

Fault

and provides:

Fault Probability

which is later used in:

Risk Assessment
Health Score Calculation
AI Recommendation Generation

# 9. Isolation Forest Architecture :

Introduction

While Random Forest predicts known faults, it cannot identify entirely new operational behaviors.

To address this limitation, Isolation Forest was introduced.

What Is Anomaly Detection?

Anomaly Detection identifies unusual patterns that differ from normal operational behavior.

Examples:

Unexpected pressure spike
Unusual flow behavior
Unknown equipment state combination
Why Isolation Forest?

Isolation Forest is:

Unsupervised
Fast
Scalable
Effective for industrial monitoring
Working Principle

Instead of learning faults, Isolation Forest isolates observations.

Rare observations are easier to isolate.

Therefore:

Normal Behavior

→ Deep Trees

Anomalies

→ Shallow Trees
Training Parameters
IsolationForest(
    contamination=0.1,
    random_state=42
)
Output

Isolation Forest returns:

1 → Normal

-1 → Anomaly

The output is converted into:

NORMAL

ANOMALY DETECTED

for dashboard display.

Why Isolation Forest Was Added

Random Forest:

Known Fault Detection

Isolation Forest:

Unknown Behavior Detection

Together they create a more robust monitoring solution.

# 10. Training Methodology :

Overview

The training process involved building two separate models:

Model 1

Random Forest

Purpose:

Fault Prediction
Model 2

Isolation Forest

Purpose:

Anomaly Detection
Random Forest Training

Implementation:

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(
    X_train,
    y_train
)
Isolation Forest Training

Implementation:

if_model = IsolationForest(
    contamination=0.1,
    random_state=42
)

if_model.fit(X_train)
Model Persistence

After training, both models were saved using Pickle.

import pickle

Example:

pickle.dump(
    rf_model,
    open("random_forest_without_alarm.pkl","wb")
)

Why Save Models?

Benefits:

Faster Startup

No retraining required.

Consistent Predictions

Same model used during deployment.

Easy Integration

Streamlit directly loads trained models.

**Deployment Workflow**

Train Models
↓

Save Models

↓

Load Models in Streamlit

↓

Accept User Input

↓

Generate Predictions

↓

Generate Recommendations

**Outcome of Training Phase**

At the end of this phase, the PoC successfully produced:

Fault Prediction Model
Fault Probability Score
Anomaly Detection Model
Risk Assessment Inputs
Health Score Inputs
AI Recommendation Inputs

These outputs became the foundation for the remaining components of the solution.

# 11. Evaluation Metrics :

Introduction

After training the Machine Learning models, it is important to evaluate their performance using objective metrics.

Evaluation metrics help determine:

Model accuracy
Reliability
Fault detection capability
False alarm rates
Overall effectiveness

For this project, the Random Forest model was evaluated using standard classification metrics.

Accuracy

Accuracy measures the percentage of correctly predicted observations.

Formula:

Accuracy=
TP+TN+FP+FN
TP+TN
	​


Where:

TP = True Positives
TN = True Negatives
FP = False Positives
FN = False Negatives
Interpretation

Example:

100 Predictions

94 Correct

Accuracy = 94%

In our POC:

Accuracy ≈ 94%

This indicates that the model correctly predicts pipeline conditions most of the time.

Precision

Precision measures how many predicted faults were actually faults.

Precision=
TP+FP/
TP
	​


Why It Matters

In industrial environments:

False fault predictions can lead to:

Unnecessary inspections
Maintenance costs
Operational disruption

High precision means fewer false alarms.

Recall

Recall measures how many actual faults were detected by the model.

Recall= TP+FN/TP


Why It Matters

Missing a real fault can result in:

Equipment damage
Production loss
Safety incidents

High recall is critical in predictive maintenance systems.

F1 Score

F1 Score combines Precision and Recall into a single metric.

F1=2×Precision+Recall/
     Precision×Recall

Why It Matters

F1 Score provides a balanced evaluation when:

False positives matter
False negatives matter

This is often the preferred metric for industrial fault detection systems.

Confusion Matrix

A confusion matrix provides a detailed breakdown of model predictions.

Actual	Predicted Normal	Predicted Fault
Normal	True Negative	False Positive
Fault	False Negative	True Positive

Benefits:

Understand model behavior
Identify prediction errors
Evaluate business impact
Why These Metrics Were Selected

These metrics provide a complete view of model performance by evaluating:

Overall accuracy
Fault detection capability
False alarm rates
Missed fault rates

Together they provide confidence that the model is suitable for PoC deployment.

# 12. Results and Performance Analysis :

Model Performance Summary

After training and evaluation, the Random Forest model demonstrated strong predictive capability.

Key Results
Metric	Result
Accuracy	~94%
Fault Detection	Successful
Probability Prediction	Available
Real-Time Prediction	Supported
Interpretation

The model successfully learned relationships between:

Pressure
Flow Rate
Temperature
Pump Speed
Compressor State
Energy Consumption

Instead of relying solely on alarms.

This is important because the system can identify risks before SCADA alarms are triggered.

Fault Prediction Performance

The model successfully identified:

Normal Operating Conditions

Example:

Pressure = 80

Flow Rate = 5

Temperature = 31

Result = NORMAL
Fault Conditions

Example:

Pressure = 105

Flow Rate = 1.2

Temperature = 75

Result = FAULT
Anomaly Detection Performance

Isolation Forest successfully identified:

Abnormal pressure-flow combinations
Unexpected operational behavior
Unknown fault patterns

Even when fault labels were unavailable.

Dashboard Validation

The Streamlit dashboard successfully displayed:

Fault prediction
Fault probability
Anomaly status
Risk level
Health score
AI recommendation

This validated the complete end-to-end workflow.

Conclusion

The achieved performance demonstrates that Machine Learning can significantly enhance traditional SCADA monitoring by providing predictive insights and decision support.

# 13. Feature Importance Analysis :
Purpose

One of the advantages of Random Forest is that it provides feature importance scores.

Feature Importance indicates:

Which sensor contributes most
to fault prediction
Why Feature Importance Matters

It helps engineers understand:

What drives faults
Which sensors are most influential
Which operational variables should be monitored closely

This increases trust in the model.

**Top Features Identified :**

**1. Pressure**

Pressure emerged as one of the strongest predictors.

Reason:

Pipeline faults often cause:

Pressure buildup
Pressure loss
Flow restrictions

**2. Energy Consumption**

Energy consumption indicates equipment workload.

Abnormal values often indicate:

Pump inefficiency
Compressor overload
Flow restrictions

**3. Flow Rate**

Flow rate directly reflects pipeline throughput.

Low flow combined with high pressure is often associated with:

Blockages
Valve restrictions

**4. Pump Speed**

Pump speed reflects operational effort.

High pump speed combined with:

High energy consumption

often indicates operational stress.

**5. Temperature**

Temperature helps identify:

Thermal stress
Overheating
Abnormal operating conditions
Business Value

Feature importance helps engineers prioritize monitoring activities.

Instead of monitoring all sensors equally, attention can be focused on high-impact operational parameters.

# 14. Operational Alert Engine :

Introduction

Although Machine Learning provides predictions, operators still require immediate visibility into critical operating conditions.

To address this, a rule-based Operational Alert Engine was developed.

Purpose

The alert engine continuously evaluates sensor readings against predefined thresholds.

Benefits:

Immediate visibility
Improved situational awareness
Faster response
Implemented Alerts
High Pressure Alert

Condition:

Pressure > 90

Output:

WARNING:
Pressure is above normal operating range
Low Flow Alert

Condition:

Flow Rate < 3

Output:

WARNING:
Flow rate below expected operating range
High Temperature Alert

Condition:

Temperature > 70

Output:

CRITICAL:
High pipeline temperature detected
High Pump Speed Alert

Condition:

Pump Speed > 1700

Output:

CRITICAL:
Pump speed exceeds expected operating range
Compressor Inactive Alert

Condition:

Compressor State = 0

Output:

WARNING:
Compressor is inactive
High Energy Consumption Alert

Condition:

Energy Consumption > 35

Output:

WARNING:
Energy consumption is above normal range
SCADA Alarm Alert

Condition:

Alarm Triggered = 1

Output:

ALERT:
SCADA Alarm has been triggered
Why Alerts Were Kept Separate From ML

Machine Learning predicts future risk.

Alerts identify current operational conditions.

Combining both provides:

Present Condition

+

Future Risk

which creates a more complete monitoring solution.

# 15. Risk Assessment Engine :
Introduction

Fault predictions alone may not be sufficient for operators.

A fault probability of:

60%

does not clearly communicate urgency.

To address this, a Risk Assessment Engine was developed.

Purpose

Convert technical outputs into business-friendly risk levels.

Outputs:

LOW

MEDIUM

HIGH
Inputs Used

The Risk Engine uses:

Fault Probability

From Random Forest

Anomaly Status

From Isolation Forest

Operational Alerts

From Alert Engine

Risk Logic
HIGH RISK

Triggered when:

Critical Alert Present

OR

Fault Probability ≥ 80%

Examples:

Pressure spike
Pump overload
Multiple simultaneous alerts
MEDIUM RISK

Triggered when:

40% ≤ Fault Probability < 80%

Examples:

Early degradation
Developing inefficiency
Operational instability
LOW RISK

Triggered when:

Fault Probability < 40%

and no critical alerts exist.

Examples:

Normal operation
Minor fluctuations
Business Benefits

Instead of forcing operators to interpret probabilities:

91%

the system presents:

HIGH RISK

which is easier to understand and act upon.

Example

Scenario:

Pressure = 105

Flow Rate = 1.2

Temperature = 75

Fault Probability = 91%

Output:

HIGH RISK

Immediate inspection recommended.

Role in the Final Solution

The Risk Assessment Engine acts as the bridge between:

Machine Learning Outputs

↓

Operational Decision Making

allowing engineers and managers to quickly understand the severity of a pipeline condition.

# 16. Health Score Engine :

Introduction

While fault predictions and risk levels provide valuable information, they may not always be easy for business users and operations managers to interpret quickly.

To provide a simple and intuitive representation of pipeline condition, a Health Score Engine was developed.

The purpose of the Health Score Engine is to convert multiple technical outputs into a single numerical indicator ranging from 0 to 100.

Objective

The Health Score represents the overall operational condition of the pipeline.

Interpretation:

Health Score	Condition
80 – 100	Excellent
50 – 79	Moderate
0 – 49	Critical

This allows both engineers and management teams to quickly understand the current state of the asset.

Inputs Used

The Health Score Engine uses:

Fault Probability

Generated by the Random Forest model.

Anomaly Detection Status

Generated by the Isolation Forest model.

Operational Risk Factors

Derived from anomaly and fault conditions.

Health Score Logic

The system begins with:

Health Score = 100

Deductions are then applied based on:

Fault Probability

Higher fault probability reduces the health score.

Example:

Fault Probability = 90%

Health Score Reduction = Significant
Anomaly Detection

If an anomaly is detected:

Health Score -= Penalty

because unusual behavior indicates operational uncertainty.

Example Scenarios
Healthy Pipeline
Fault Probability = 3%

Anomaly Status = NORMAL

Result:

Health Score = 98
Moderate Risk Pipeline
Fault Probability = 45%

Anomaly Status = NORMAL

Result:

Health Score ≈ 65
Critical Pipeline
Fault Probability = 99%

Anomaly Detected

Result:

Health Score ≈ 10
Benefits

The Health Score provides:

Quick Understanding

Users can understand pipeline condition instantly.

Executive Reporting

Management teams prefer a single score over multiple technical metrics.

Trend Monitoring

Health scores can be tracked over time to identify degradation trends.

Role in the PoC

The Health Score Engine acts as a simplified representation of overall pipeline health and complements both risk assessment and fault prediction.

# 17. Generative AI Layer (Qwen3 + Ollama + LangChain) :
Introduction

Machine Learning models can identify faults and anomalies, but they do not explain the results in a way that is easily understandable by engineers and operators.

To bridge this gap, a Generative AI layer was introduced into the solution.

This layer converts model outputs and sensor readings into engineering-style maintenance recommendations.

Objective

Transform raw analytical outputs into actionable recommendations.

Instead of displaying:

Fault Probability = 91%

the system provides:

Possible Root Cause

Risk Level

Recommended Maintenance Actions

This improves decision-making and usability.

Large Language Model Selection

The selected model was:

Qwen3:8B

Reasons:

Local Deployment

Runs entirely on local hardware.

No API Cost

No recurring cloud API expenses.

Data Privacy

Operational data remains within the local environment.

Strong Reasoning Capability

Provides detailed engineering-style recommendations.

Ollama Integration

The model is served locally through Ollama.

Installation:

ollama pull qwen3:8b

Benefits:

Simple deployment
Local inference
Offline operation
LangChain Integration

LangChain was used as the orchestration layer.

Purpose:

Manage prompts
Communicate with Ollama
Simplify model interaction

Implementation:

from langchain_ollama import ChatOllama
Input to the LLM

The model receives:

Sensor Readings
Pressure
Flow Rate
Temperature
Pump Speed
Energy Consumption
ML Outputs
Fault Prediction
Fault Probability
Anomaly Results
Normal
Anomaly Detected
Operational Alerts

Generated by the Alert Engine.

Output Generated

The LLM generates:

Fault Summary
Possible Root Cause
Risk Level
Recommended Maintenance Action
Value Added by Generative AI

Without AI:

Fault = Yes

With AI:

Fault Detected

Likely Cause:
Flow Restriction

Recommended Action:
Inspect Valve and Pipeline Segment

This significantly improves usability and operator experience.

# 18. Prompt Engineering Journey :

Introduction

Prompt Engineering became one of the most important parts of the project.

Initially, the model produced inaccurate and overly aggressive recommendations.

The prompt was gradually refined to improve reasoning quality.

Initial Issues

The model sometimes suggested:

Pipe Rupture

without sufficient evidence.

Corrosion

even when no supporting sensor data existed.

Mechanical Damage

without operational justification.

These outputs were not suitable for engineering use.

Root Cause

The LLM attempted to fill information gaps using general knowledge.

This behavior is commonly known as hallucination.

Improvements Made

Several rules were added.

Use Only Sensor Data

The model was instructed to reason strictly from the provided inputs.

Restrict Unsupported Claims

The model was prohibited from assuming:

Corrosion
Erosion
Pipe Rupture
Mechanical Damage
Leaks

unless strong evidence existed.

Focus on Sensor Relationships

Examples:

High Pressure
+
Low Flow

Suggest:

Blockage

Valve Restriction

Flow Obstruction
Alarm Validation Logic

If:

Alarm = Triggered

But

Sensors = Normal

Recommend:

Sensor Verification

Alarm Validation

instead of maintenance.

Final Outcome

The final prompt significantly improved:

Accuracy
Engineering relevance
Recommendation quality
Consistency

The resulting recommendations closely resemble those expected from a pipeline reliability engineer.

# 19. Streamlit Dashboard Architecture :
Introduction

A Streamlit dashboard was developed to provide an intuitive user interface for the PoC.

The dashboard acts as the presentation layer of the solution.

Objective

Allow users to:

Enter sensor values
Run analysis
View predictions
View AI recommendations

without interacting directly with the code.

Main Components
Sidebar Inputs

Users enter:

Segment ID
Pressure
Flow Rate
Temperature
Valve Status
Pump State
Pump Speed
Compressor State
Energy Consumption
Alarm Triggered
Prediction Section

Displays:

Fault Prediction

Fault Probability

Anomaly Status
Operational Alerts

Displays:

Warning Alerts

Critical Alerts

generated by the Alert Engine.

Risk Assessment

Displays:

LOW

MEDIUM

HIGH

risk levels.

Health Score

Displays:

0-100

pipeline health score.

AI Recommendation Section

Displays recommendations generated by Qwen3.

Feature Importance Chart

Visualizes important model features using Plotly.

Benefits

The dashboard makes the solution:

User-friendly
Interactive
Demonstration-ready
Suitable for management presentations

# 20. End-to-End Workflow :

Overview

The final architecture integrates multiple components into a single intelligent monitoring solution.

Step 1: User Input

The user enters sensor readings through the Streamlit dashboard.

Example:

Pressure = 98.49

Flow Rate = 1.61

Temperature = 30.61
Step 2: Input Validation

The system validates:

Missing values
Invalid values
Negative values

before processing.

Step 3: Fault Prediction

The validated data is passed to:

Random Forest

Output:

Fault

Probability
Step 4: Anomaly Detection

The same data is passed to:

Isolation Forest

Output:

Normal

or

Anomaly Detected
Step 5: Operational Alerts

Threshold-based alerts are generated.

Examples:

High Pressure

Low Flow

High Temperature
Step 6: Risk Assessment

The Risk Engine combines:

Fault Probability
Anomaly Status
Alerts

to determine:

LOW

MEDIUM

HIGH

risk.

Step 7: Health Score Calculation

Pipeline health is converted into:

0-100

score.

Step 8: AI Recommendation Generation

The following information is sent to Qwen3:

Sensor Readings

Fault Prediction

Fault Probability

Anomaly Status

Operational Alerts

The model generates:

Fault Summary

Root Cause

Risk Assessment

Maintenance Recommendation
Step 9: Dashboard Display

The final dashboard displays:

Predictions
Alerts
Risk Level
Health Score
AI Recommendation

in a single consolidated view.

Final Workflow Diagram
User Input
      ↓
Input Validation
      ↓
Random Forest
(Fault Prediction)
      ↓
Isolation Forest
(Anomaly Detection)
      ↓
Alert Engine
      ↓
Risk Engine
      ↓
Health Score Engine
      ↓
Qwen3 + LangChain
      ↓
Streamlit Dashboard

# 21. Testing and Validation :

Objective

The primary objective of testing was to validate the behavior of all components of the solution under different operational conditions.

The testing phase ensured that:

Random Forest predictions were accurate
Isolation Forest anomaly detection worked correctly
Risk assessment logic behaved as expected
Health score calculations were consistent
AI-generated recommendations were relevant and actionable
Testing Approach

The solution was evaluated using multiple operational scenarios ranging from normal conditions to critical fault conditions.

Each test case was designed to simulate realistic pipeline behavior.

The following aspects were validated:

Fault Prediction

Verify that the Random Forest model correctly identifies fault and normal conditions.

Anomaly Detection

Verify that Isolation Forest correctly identifies abnormal operational patterns.

Risk Assessment

Validate LOW, MEDIUM, and HIGH risk classifications.

Health Score

Validate health score calculations across different operational scenarios.

AI Recommendations

Verify that recommendations are:

Relevant
Practical
Based on sensor evidence
Free from unsupported assumptions
Key Test Scenarios
Test Case 1 – Normal Operation

Expected Result:

Fault Prediction = NORMAL

Anomaly Status = NORMAL

Risk Level = LOW

Health Score > 90

Purpose:

Validate healthy pipeline behavior.

Test Case 2 – SCADA Alarm Only

Expected Result:

Fault Prediction = NORMAL

Risk = LOW

Recommendation:
Validate alarm and sensors

Purpose:

Ensure the system does not overreact to alarms without supporting evidence.

Test Case 3 – High Pressure + Low Flow

Expected Result:

Possible Cause:
Blockage

Valve Restriction

Flow Obstruction

Purpose:

Validate engineering reasoning.

Test Case 4 – Critical Fault Scenario

Expected Result:

Fault = FAULT

Anomaly = DETECTED

Risk = HIGH

Health Score < 20

Purpose:

Validate worst-case operating conditions.

Test Case 5 – Energy Inefficiency

Expected Result:

Early-stage degradation

Equipment overload

Operational inefficiency

Purpose:

Validate predictive maintenance capabilities.

Test Case 6 – Pump Overload

Expected Result:

High Pump Speed

High Energy Consumption

High Risk

Purpose:

Validate overload detection.

Test Case 7 – Thermal Stress

Expected Result:

High Temperature

Cooling issue investigation

Purpose:

Validate temperature-based recommendations.

Test Case 8 – Compressor Failure

Expected Result:

Compressor Inactive

Flow Impact Analysis

Operational Review

Purpose:

Validate equipment status monitoring.

Test Case 9 – Moderate Risk Condition

Expected Result:

Risk = MEDIUM

Maintenance Review Recommended

Purpose:

Validate medium-risk classification.

Test Case 10 – Multi-Fault Scenario

Expected Result:

Multiple Alerts

High Risk

Comprehensive Recommendation

Purpose:

Validate system behavior under complex operating conditions.

Testing Outcome

All major system components performed as expected.

The combination of:

Random Forest
Isolation Forest
Risk Engine
Health Score Engine
Qwen3 Recommendation Engine

successfully produced meaningful outputs across all tested scenarios.

# 22. Business Benefits :
Operational Benefits
Early Fault Detection

The system identifies potential faults before critical failure occurs.

Benefits:

Faster response
Reduced downtime
Improved reliability
Enhanced Monitoring

Traditional monitoring focuses on current conditions.

The proposed solution provides:

Current State

+

Future Risk

which significantly improves decision-making.

Faster Root Cause Analysis

Instead of manually interpreting multiple sensor readings, operators receive AI-generated explanations.

This reduces troubleshooting effort.

Financial Benefits
Reduced Maintenance Costs

Predictive maintenance enables organizations to repair equipment before major failures occur.

Benefits:

Lower repair costs
Reduced emergency maintenance
Reduced Downtime

Unexpected shutdowns can be extremely expensive.

Early detection helps:

Maintain production
Improve asset availability
Improved Asset Utilization

Assets can be operated more efficiently through continuous monitoring and optimization.

Safety Benefits
Reduced Operational Risk

The solution identifies:

Pressure anomalies
Equipment overload
Abnormal operating conditions

before they become critical.

Improved Situational Awareness

Operators receive:

Alerts
Risk assessments
Recommendations

from a single platform.

Better Decision Support

The AI recommendation engine provides practical maintenance guidance that supports engineering decision-making.

# 23. Limitations :

Although the PoC successfully demonstrates the feasibility of AI-powered pipeline monitoring, several limitations remain.

Synthetic Dataset

The dataset was obtained from Kaggle and does not represent live production data.

As a result:

Sensor distributions may differ from real environments
Operational complexity may be lower than production systems
No Real-Time Data Streaming

The solution currently processes manually entered sensor values.

Future systems should support:

Kafka
MQTT
SCADA Streaming
No Historian Integration

The PoC does not currently integrate with:

PI Historian
SCADA Historians
Industrial Data Lakes
Snapshot-Based Analysis

Predictions are based on current sensor readings only.

The system does not yet analyze:

Historical trends
Time-series patterns
Long-term degradation
Local Deployment

The current implementation runs locally.

It is not yet optimized for:

Cloud deployment
Enterprise scalability
High availability
# 24. Future Scope :

The current PoC provides a strong foundation for future enhancements.

Real-Time Streaming Architecture

Future versions can integrate:

Kafka
MQTT
Azure Event Hub

to process live SCADA data.

Historian Integration

Integration with:

PI Historian
OSIsoft
Industrial Data Platforms

would provide richer historical context.

Time-Series Forecasting

Future models could predict:

Pressure trends
Flow trends
Equipment degradation

using:

LSTM
Prophet
Transformer Models
Cloud Deployment

The solution can be deployed on:

Azure
AWS
GCP

to improve scalability and accessibility.

Retrieval-Augmented Generation (RAG)

Future AI recommendations can be enhanced using:

Maintenance manuals
Standard Operating Procedures (SOPs)
Historical incident reports

This would improve recommendation accuracy.

Agentic AI

Future versions may include:

Maintenance Planning Agents
Root Cause Analysis Agents
Alert Investigation Agents

that autonomously assist engineers.

Digital Twin Integration

The solution could eventually be integrated with a digital twin of the pipeline network to provide simulation-driven insights.

# 25. Conclusion, Deliverables and Supporting Artifacts :
Conclusion

The AI-Based Pipeline Fault Detection and Monitoring System successfully demonstrates how Artificial Intelligence can enhance traditional SCADA monitoring systems.

The final solution combines:

Random Forest Fault Prediction
Isolation Forest Anomaly Detection
Operational Alert Engine
Risk Assessment Engine
Health Score Engine
Qwen3 AI Recommendation Engine
Streamlit Dashboard

into a single intelligent monitoring platform.

The system is capable of:

Predicting faults
Detecting anomalies
Assessing risk
Monitoring pipeline health
Providing engineering recommendations

This PoC validates the feasibility of applying AI and Generative AI to industrial monitoring and predictive maintenance use cases.

GDrive Deliverables Structure
AI-Based-Pipeline-Fault-Detection-System
│
├── Source Code
│   ├── app.py
│   ├── src/
│   ├── models/
│   └── requirements.txt
│
├── Dataset Information
│   ├── Dataset Link
│   └── Dataset Description
│
├── Documentation
│   └── Final PoC Document
│
├── Model Files
│   ├── random_forest_without_alarm.pkl
│   └── isolation_forest.pkl
│
├── Screenshots
│   ├── Dashboard Home
│   ├── Normal Scenario
│   ├── Fault Scenario
│   ├── Anomaly Scenario
│   └── AI Recommendation Output
│
└── Demo Assets
    └── Presentation / Demo Notes
    
Screenshots Section
Screenshot 1 – Dashboard Home Screen

[Insert Screenshot]

Screenshot 2 – Normal Operating Condition

[Insert Screenshot]

Screenshot 3 – Fault Prediction Scenario

[Insert Screenshot]

Screenshot 4 – Anomaly Detection Scenario

[Insert Screenshot]

Screenshot 5 – High Risk Condition

[Insert Screenshot]

Screenshot 6 – AI Generated Maintenance Recommendation

[Insert Screenshot]

Final Project Summary

Project Title: AI-Based Pipeline Fault Detection and Monitoring System

Technology Stack:

Python
Pandas
Scikit-learn
Random Forest
Isolation Forest
Streamlit
Plotly
LangChain
Ollama
Qwen3:8B

Key Outcome:

Developed an intelligent monitoring platform capable of fault prediction, anomaly detection, risk assessment, health scoring, and AI-powered maintenance recommendations for Oil & Gas pipeline operations.