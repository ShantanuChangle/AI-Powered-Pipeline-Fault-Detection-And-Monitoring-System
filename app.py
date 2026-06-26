import streamlit as st
import pandas as pd
import plotly.express as px

# st.write("App Loaded Successfully")

from src.pipeline_service import (
    predict_fault,
    detect_anomaly,
    generate_recommendation,
    calculate_risk_level,
    calculate_health_score,
    check_critical_conditions
)

st.set_page_config(
    page_title="Pipeline Monitoring",
    page_icon="⛽",
    layout="wide"
)

# -------------------------
# Header
# -------------------------

st.title("AI Powered Pipeline Fault Detection System")

st.markdown(
    "Real-time Oil & Gas Pipeline Monitoring with smart recommendations"
)

st.divider()

# -------------------------
# Sidebar Inputs
# -------------------------

# st.sidebar.header("Pipeline Sensor Inputs")
st.sidebar.markdown("""
# Sensor Configuration

Enter real-time pipeline readings
for intelligent health assessment:
""")

# st.sidebar.divider()

segment_id = st.sidebar.number_input(
    "Segment ID",
    value=16
)

pressure = st.sidebar.number_input(
    "Pressure (psi)",
    value=98.49,
    help="Normal operating range: 65 - 90 psi"
)

flow_rate = st.sidebar.number_input(
    "Flow Rate (MMSCFD)",
    value=1.61,
    help="Normal operating range: 3 - 6 MMSCFD"
)

temperature = st.sidebar.number_input(
    "Temperature (°C)",
    value=30.61,
    help="Normal operating range: 28 - 40 °C"
)

valve_status = st.sidebar.number_input(
    "Valve Status",
    value=2
)

pump_state = st.sidebar.number_input(
    "Pump State",
    value=1
)

pump_speed = st.sidebar.number_input(
    "Pump Speed (RPM)",
    value=1368.7,
    help="Normal operating range: 1100 - 1500 RPM"
)

compressor_state = st.sidebar.number_input(
    "Compressor State",
    value=1
)

energy_consumption = st.sidebar.number_input(
    "Energy Consumption (kWh)",
    value=37.07,
    help="Normal operating range: 10 - 35 kWh"
)

alarm_triggered = st.sidebar.number_input(
    "Alarm Triggered",
    value=1
)

analyze = st.sidebar.button(
    "Analyze Pipeline"
)

# -------------------------
# Prediction Logic
# -------------------------

if not analyze:

    st.success(
        "🟢 System Ready for Pipeline Analysis"
    )

    st.caption(
        "Provide pipeline sensor readings from the left panel and click Analyze Pipeline."
    )

if analyze:
    # st.write("Button Clicked")
    if pressure <= 0:
        st.error(
            "Pressure must be greater than 0."
        )
        st.stop()

    if flow_rate <= 0:
        st.error(
            "Flow Rate must be greater than 0."
        )
        st.stop()

    if temperature <= 0:
        st.error(
            "Temperature must be greater than 0."
        )
        st.stop()

    if pump_speed <= 0:
        st.error(
            "Pump Speed must be greater than 0."
        )
        st.stop()

    if energy_consumption <= 0:
        st.error(
            "Energy Consumption must be greater than 0."
        )
        st.stop()

    sensor_values = [
        pressure,
        flow_rate,
        temperature,
        pump_speed,
        energy_consumption
    ]

    if all(v == 0 for v in sensor_values):

        st.error(
            "All sensor values cannot be zero."
        )

        st.stop()

    alerts = check_critical_conditions(
        pressure,
        flow_rate,
        temperature,
        valve_status,
        pump_state,
        pump_speed,
        compressor_state,
        energy_consumption,
        alarm_triggered
    )

    sensor_data = {
        "segment_id": [segment_id],
        "pressure": [pressure],
        "flow_rate": [flow_rate],
        "temperature": [temperature],
        "valve_status": [valve_status],
        "pump_state": [pump_state],
        "pump_speed": [pump_speed],
        "compressor_state": [compressor_state],
        "energy_consumption": [energy_consumption],
        "alarm_triggered": [alarm_triggered]
    }

    input_df = pd.DataFrame(sensor_data)

    fault_prediction, fault_probability = predict_fault(
        input_df
    )

    anomaly_status = detect_anomaly(
        input_df
    )

    risk_level = calculate_risk_level(
        fault_probability,
        anomaly_status,
        alerts
    )

    health_score = calculate_health_score(
        fault_probability,
        anomaly_status
    )

    with st.spinner(
        "Inspecting sensor readings, evaluating risk, and generating maintenance recommendations..."
    ):

        recommendation = generate_recommendation(
            sensor_data,
            fault_prediction,
            fault_probability,
            anomaly_status,
            alerts
        )
    
    st.success(
        "Pipeline analysis completed successfully."
    )

    # -------------------------
    # Metrics Row
    # -------------------------

    st.subheader("Prediction Results")

    if alerts:
        st.subheader("Operational Alerts")
        for alert in alerts:
            if "CRITICAL" in alert or "ALERT" in alert:
                st.error(alert)
            else:
                st.warning(alert)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "Fault Prediction",
            "FAULT"
            if fault_prediction == 1
            else "NORMAL"
        )

    with col2:
        st.metric(
            "Fault Probability",
            f"{fault_probability:.2%}"
        )

    with col3:
        st.metric(
            "Anomaly Status",
            anomaly_status
        )
    
    with col4:
        if risk_level == "HIGH":
            st.error("🔴 HIGH RISK")
        elif risk_level == "MEDIUM":
            st.warning("🟡 MEDIUM RISK")
        else:
            st.success("🟢 LOW RISK")

    with col5:
        st.metric(
            "Health Score",
            f"{health_score}/100"
        )

    st.subheader("Risk Assessment")

    if risk_level == "HIGH":
        st.error(
            """
            🔴 HIGH RISK CONDITION

            Immediate inspection is recommended.

            Potential operational and safety impact detected.
            """
        )
    elif risk_level == "MEDIUM":

        st.warning(
            """
            🟡 MEDIUM RISK CONDITION

            Maintenance review is recommended.

            Pipeline behavior should be monitored closely.
            """
        )
    else:

        st.success(
            """
            🟢 LOW RISK CONDITION

            Pipeline operating normally.

            No immediate maintenance action required.
            """
        )

    st.subheader("Pipeline Health")

    st.progress(
        health_score / 100
    )

    if health_score >= 80:
        st.success(
            f"Excellent Pipeline Health ({health_score}/100)"
        )
    elif health_score >= 50:
        st.warning(
            f"Moderate Pipeline Health ({health_score}/100)"
        )
    else:
        st.error(
            f"Critical Pipeline Health ({health_score}/100)"
        )

    st.divider()

    # -------------------------
    # AI Recommendation
    # -------------------------

    st.subheader(
        "AI Generated Maintenance Recommendation"
    )

    st.info(recommendation)

    st.divider()

    # -------------------------
    # Feature Importance
    # -------------------------

    st.subheader(
        "Model Feature Importance"
    )

    feature_df = pd.read_csv(
        "data/feature_importance.csv"
    )

    fig = px.bar(
        feature_df,
        x="Importance",
        y="Feature",
        orientation="h",
        title="Feature Importance"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )