
# 🛡️ PhishGuard AI

### Intelligent Phishing URL Detection System

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Tests](https://github.com/pranaychandra06/phishguard-ai/actions/workflows/tests.yml/badge.svg)

## 📌 Project Overview

PhishGuard AI is a machine learning-based cybersecurity
application designed to identify potentially malicious
URLs through intelligent URL feature analysis.

The application provides an interactive security
dashboard, risk scoring, feature analysis, scan history,
and machine learning performance visualization.

## 🚀 Key Features

- Machine learning-based phishing URL detection
- 20 URL security features
- Random Forest classification
- Interactive risk score visualization
- Phishing, Suspicious and Likely Safe classification
- Session-based scan history
- Downloadable CSV security reports
- Confusion matrix visualization
- Feature importance analysis
- 12 automated unit tests
- GitHub Actions CI workflow
- Privacy-friendly URL analysis

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| Scikit-learn | Machine learning |
| Pandas | Data processing |
| NumPy | Numerical computation |
| Plotly | Data visualization |
| Joblib | Model serialization |
| Pytest | Automated testing |
| GitHub Actions | Continuous integration |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Enters URL] --> B[Streamlit Dashboard]
    B --> C[URL Validation]
    C --> D[Feature Extraction Engine]
    D --> E[Random Forest Model]
    E --> F[Risk Score Calculation]
    F --> G[Likely Safe]
    F --> H[Suspicious]
    F --> I[Potential Phishing]
    G --> J[Security Report]
    H --> J
    I --> J
    J --> K[Optional Session History]
```

## 📊 Dataset

This project uses the PhiUSIIL Phishing URL Dataset
from the UCI Machine Learning Repository.

- Total URLs: 235,795
- Legitimate URLs: 134,850
- Phishing URLs: 100,945
- License: CC BY 4.0

Dataset source:

https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

Download and extract the dataset into the data folder.
Rename the CSV file to phishing_urls.csv.

## 🧠 Machine Learning Model

The application uses a Random Forest Classifier
trained on URL-derived security features.

Model evaluation uses hostname-grouped splitting
to reduce overlap between training and testing data.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Feature Importance

Actual evaluation results are available in
models/metrics.json and the ML Analytics dashboard.

## 📂 Project Structure

```text
phishguard-ai/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .streamlit/
│   └── config.toml
├── assets/
├── data/
├── models/
│   ├── phishing_model.pkl
│   ├── metrics.json
│   └── feature_names.json
├── tests/
│   └── test_features.py
├── utils/
│   ├── __init__.py
│   └── features.py
├── app.py
├── database.py
├── train_model.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/pranaychandra06/phishguard-ai.git
cd phishguard-ai
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If model files are unavailable, download the dataset
and train the model:

```bash
python train_model.py
```

Run the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## 🧪 Automated Testing

```bash
python -m pytest tests/ -v
```

The test suite validates URL feature extraction,
HTTPS detection, IP address detection, suspicious
keywords, entropy calculation and other URL features.

## 🔒 Privacy and Security

- Submitted websites are not visited.
- URL analysis is performed on text only.
- Scan history is optional and session-based.
- Query strings and credentials are not saved in history.

## ⚠️ Limitations

This project is an educational cybersecurity tool.

Predictions are not guarantees of website safety.
The risk score is not a calibrated probability.

Previously unseen phishing techniques may not be
detected. Related domains may also introduce residual
data leakage during model evaluation.

## 👨‍💻 Developer

**Kankala Pranay Chandra**

B.Tech CSE (Cyber Security)

Institute of Aeronautical Engineering, Hyderabad

- GitHub: https://github.com/pranaychandra06
- LinkedIn: https://www.linkedin.com/in/kankala-pranay-chandra-072110283/
- Portfolio: https://pranay-portfolio-beige.vercel.app/

---

Developed as a cybersecurity and machine learning
portfolio project.

## 📸 Application Screenshots

### Dashboard
![Dashboard](assets/dashboard.png)

### URL Threat Scanner
![Scanner](assets/scanner.png)

### Scan History
![History](assets/history.png)

### Machine Learning Analytics
![Analytics](assets/analytics.png)

### Feature Importance
![Features](assets/features.png)
## 🌐 Live Demo

[Launch PhishGuard AI](## 🌐 Live Demo

[Launch PhishGuard AI](https://phishguard-ai-pranay.streamlit.app/))