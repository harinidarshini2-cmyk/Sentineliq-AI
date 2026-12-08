# 🛡️ SentinelIQ-AI
### ML-Powered Cyber Threat Detection & Intelligence Platform

**SentinelIQ** is an intelligent cybersecurity analytics platform that combines Machine Learning, Generative AI, anomaly detection, and Retrieval-Augmented Generation (RAG) to identify suspicious network activity, investigate potential threats, and generate meaningful security insights.

The platform uses trained ML models to analyze network behavior and an AI-powered investigation workflow to explain detection results and recommend defensive actions.

---

## 🚀 Project Overview

Traditional cybersecurity monitoring can generate large volumes of security events, making it difficult to identify unusual behavior and investigate potential threats efficiently.

SentinelIQ addresses this challenge through a hybrid AI architecture that combines predictive machine learning with generative intelligence.

It aims to transform raw network activity into understandable security insights through automated analysis and human-guided investigation.

## 🎯 Key Features

- **ML-Based Threat Detection:** Uses a Random Forest classifier to identify suspicious network activity.
- **Anomaly Detection:** Applies Isolation Forest to identify unusual network behavior.
- **Risk Scoring:** Combines classification probability and anomaly scores into an indicative risk score.
- **Generative AI Investigation:** Generates natural-language explanations of detection results.
- **RAG-Based Knowledge Retrieval:** Retrieves relevant defensive cybersecurity knowledge using TF-IDF similarity search.
- **AI Investigation Workflow:** Organizes threat triage, knowledge retrieval, evidence review, and explanation.
- **Security Recommendations:** Provides defensive recommendations based on detected network indicators.
- **Interactive Dashboard:** Visualizes threat predictions, risk scores, model signals, and investigation results.
- **REST API:** Provides endpoints for integrating threat analysis into other applications.

## 🧠 AI & ML Architecture

SentinelIQ follows a hybrid AI architecture:

1. **Data Processing:** Processes network activity features such as packet count, traffic volume, failed logins, and connection rate.
2. **Machine Learning:** Uses Random Forest for suspicious activity classification.
3. **Anomaly Detection:** Uses Isolation Forest to identify deviations from normal network behavior.
4. **Risk Assessment:** Calculates an indicative risk score using model outputs.
5. **Generative AI:** Uses Gemini API (optional) to explain detection results.
6. **Knowledge Retrieval:** Retrieves relevant defensive security notes.
7. **Investigation Workflow:** Combines detection, retrieval, explanations, and defensive recommendations.
8. **Visualization:** Presents the results through an interactive dashboard.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithms | Random Forest, Isolation Forest |
| Generative AI | Google Gemini API (optional) |
| Knowledge Retrieval | TF-IDF, Scikit-learn |
| Backend | FastAPI |
| Frontend / Dashboard | Streamlit |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib |
| API Testing | FastAPI Swagger UI |
| Version Control | Git, GitHub |

## 🏗️ Project Structure

```text
SentinelIQ/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   ├── config.py
│   ├── detector.py
│   ├── investigator.py
│   ├── llm.py
│   └── rag.py
│
├── data/
│   └── security_notes.md
│
├── scripts/
│   ├── generate_demo_data.py
│   └── train_model.py
│
├── models/
│   └── Generated model files
│
├── tests/
│   └── test_core.py
│
├── dashboard.py
├── run_api.py
├── run_dashboard.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10 or above
- Visual Studio Code
- Git
- Internet connection for optional Gemini API integration

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/sentineliq-ai-cyber-intelligence.git
```

### Step 2: Navigate to the project

```bash
cd sentineliq-ai-cyber-intelligence
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Generate demonstration data

```bash
python scripts/generate_demo_data.py
```

### Step 6: Train the ML models

```bash
python scripts/train_model.py
```

This generates the classification and anomaly detection models inside the `models/` directory.

### Step 7: Start the FastAPI backend

```bash
python run_api.py
```

API documentation:

http://127.0.0.1:8000/docs

### Step 8: Start the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
python run_dashboard.py
```

The dashboard will be available at:

http://localhost:8501

## 🔑 Optional Gemini API Configuration

SentinelIQ supports an optional Gemini API integration for AI-generated investigation explanations.

1. Create a copy of `.env.example` named `.env`.
2. Add your Gemini API key.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-1.5-flash
API_URL=http://127.0.0.1:8000
```

3. Restart the backend.

**Security:** Never upload your API key or `.env` file to GitHub.

Without an API key, SentinelIQ uses its local explanation fallback.

## 📊 Model Evaluation

The ML training pipeline evaluates the classifier using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC (when applicable)

The project also uses an Isolation Forest model for anomaly scoring.

**Note:** The included dataset is synthetically generated for development and testing. Its results should not be treated as real-world cybersecurity performance. Real-world evaluation requires properly mapped and validated network traffic datasets.

## 🔮 Future Enhancements

- Integration with real-world datasets such as CICIDS2017 and UNSW-NB15.
- Advanced deep learning-based network traffic analysis.
- XGBoost-based threat classification.
- Advanced embedding-based RAG with FAISS.
- Multi-agent investigation using LangGraph.
- ML experiment tracking using MLflow.
- PostgreSQL-based security event storage.
- React-based enterprise dashboard.
- Docker-based deployment.
- Real-time network event monitoring.
- Model drift monitoring and explainable AI.

## 🎓 Project Objective

The objective of SentinelIQ is to explore how Machine Learning and Generative AI can work together to improve cybersecurity analytics, threat identification, investigation, and security decision support.

This project demonstrates practical applications of AI, ML, NLP, API development, and intelligent automation.

## Responsible Use

SentinelIQ is developed for educational and defensive cybersecurity purposes. AI-generated predictions should be validated before making security decisions. Use only authorized datasets and systems.
