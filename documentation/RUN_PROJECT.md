# AI-Based Pipeline Fault Detection and Monitoring System

## Local Setup & Execution Guide

Follow the steps below to set up and run the project on your local machine.

---

# Prerequisites

Ensure the following software is installed:

- Python 3.11 or 3.12
- Git
- Ollama
- Internet connection (only required once to download the LLM)

---

# Step 1: Clone the Repository

```bash
git clone https://github.com/<your-username>/AI-Based-Pipeline-Fault-Detection-System.git
```

Navigate into the project folder.

```bash
cd AI-Based-Pipeline-Fault-Detection-System
```

---

# Step 2: (Optional) Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate the virtual environment

Command Prompt

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

> If you prefer not to use a virtual environment, you can skip this step.

---

# Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

# Step 4: Install Ollama

Download and install Ollama from:

https://ollama.com/download

Verify installation

```bash
ollama --version
```

---

# Step 5: Download the LLM

Current project uses:

### Option 1 (Recommended for Low RAM Systems)

```bash
ollama pull gemma3:1b
```

### Option 2 (Best Recommendation Quality)

```bash
ollama pull qwen3:8b
```

> Qwen3:8B requires approximately 6–8 GB of free RAM.

---

# Step 6: Update Model Name (If Required)

Open

```
src/pipeline_service.py
```

Locate:

```python
llm = ChatOllama(
    model="gemma3:1b",
    temperature=0
)
```

Change the model name if you wish to use another installed model.

Examples

```python
model="gemma3:1b"
```

or

```python
model="qwen3:8b"
```

---

# Step 7: Verify Model Files

Ensure the following trained models are present.

```
models/
│
├── random_forest_model.pkl
└── isolation_forest_model.pkl
```

These are pre-trained models.

**No retraining is required.**

---

# Step 8: Verify Dataset

Ensure the following files exist.

```
data/
│
├── pipeline_data.csv
└── feature_importance.csv
```

---

# Step 9: Start Ollama

Normally Ollama starts automatically after installation.

If not, run:

```bash
ollama serve
```

Leave this terminal running.

Open another terminal for the next step.

---

# Step 10: Run the Streamlit Application

```bash
streamlit run app.py
```

---

# Step 11: Open the Dashboard

Streamlit will automatically open the application.

If not, open your browser and visit:

```
http://localhost:8501
```

---

# Step 12: Test the Application

1. Enter pipeline sensor values using the left panel.
2. Click **Analyze Pipeline**.
3. The system will generate:

- Fault Prediction
- Fault Probability
- Anomaly Detection
- Operational Alerts
- Risk Level
- Pipeline Health Score
- AI-Generated Maintenance Recommendation

---

# Troubleshooting

## Model Not Found

Download the model again.

```bash
ollama pull gemma3:1b
```

or

```bash
ollama pull qwen3:8b
```

---

## Ollama Connection Error

Start Ollama.

```bash
ollama serve
```

---

## Missing Python Packages

Reinstall dependencies.

```bash
pip install -r requirements.txt
```

---

## Streamlit Not Found

Install Streamlit.

```bash
pip install streamlit
```

---

## Verify Installed Models

```bash
ollama list
```

Example output

```
NAME

gemma3:1b
qwen3:8b
```

---

## Verify Running Model

```bash
ollama ps
```

---

# Project Structure

```
AI-Based-Pipeline-Fault-Detection-System
│
├── app.py
├── requirements.txt
├── README.md
├── models/
├── data/
├── src/
├── documentation/
└── screenshots/
```

---

# Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- Plotly
- Random Forest
- Isolation Forest
- Ollama
- LangChain
- Local Large Language Models (Gemma / Qwen)

---

# Notes

- This project uses pre-trained Machine Learning models.
- Retraining is **not required** unless the `.pkl` files are missing.
- Ensure Ollama is running before clicking **Analyze Pipeline**.
- For systems with limited RAM, use **Gemma3:1B**.
- For the best recommendation quality, use **Qwen3:8B** if sufficient memory is available.