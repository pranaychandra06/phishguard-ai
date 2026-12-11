
import json
import joblib
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

from pathlib import Path
from urllib.parse import urlparse

from utils.features import extract_features
from database import (
    init_db,
    save_scan,
    get_history,
    clear_history
)

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="PhishGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #080d18;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background-color: #101827;
}

[data-testid="stMetric"] {
    background-color: #131e2e;
    border: 1px solid #263449;
    padding: 20px;
    border-radius: 14px;
}

.stButton > button {
    background-color: #00b894;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    min-height: 45px;
}

.stButton > button:hover {
    background-color: #009e80;
    color: white;
}

.hero {
    padding: 28px;
    border-radius: 16px;
    background: linear-gradient(
        120deg, #101827, #12332e
    );
    border: 1px solid #24443f;
    margin-bottom: 25px;
}

.hero h1 {
    color: #00e5b0;
    margin: 0;
}

.hero p {
    color: #94a3b8;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return joblib.load(
        BASE_DIR / "models" / "phishing_model.pkl"
    )


@st.cache_data
def load_metrics():
    with open(
        BASE_DIR / "models" / "metrics.json"
    ) as file:
        return json.load(file)


@st.cache_data
def load_feature_names():
    with open(
        BASE_DIR / "models" / "feature_names.json"
    ) as file:
        return json.load(file)


try:
    model = load_model()
    metrics = load_metrics()
    feature_names = load_feature_names()

except FileNotFoundError:
    st.error(
        "Model files not found. "
        "Run python train_model.py first."
    )
    st.stop()


init_db()

st.sidebar.title("🛡️ PhishGuard AI")
st.sidebar.caption("Cybersecurity Intelligence Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "URL Scanner",
        "Scan History",
        "ML Analytics",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.success("ML Model Loaded")
st.sidebar.caption("Developed by Kankala Pranay Chandra")
st.sidebar.caption("Version 1.0.0")


history = pd.DataFrame(
    get_history(),
    columns=[
        "URL",
        "Prediction",
        "Risk Score",
        "Scanned At"
    ]
)


def render_scanner():
    st.subheader("🔍 URL Threat Scanner")

    url = st.text_input(
        "Enter a URL to analyze",
        placeholder="https://example.com",
        max_chars=4096
    )

    remember = st.checkbox(
        "Save this scan to local history",
        value=False
    )

    if st.button(
        "Analyze URL",
        use_container_width=True
    ):
        url = url.strip()

        if not url:
            st.warning("Please enter a URL.")
            return

        try:
            normalized = (
                url if "://" in url
                else "https://" + url
            )

            parsed = urlparse(normalized)

            if (
                parsed.scheme not in ["http", "https"]
                or not parsed.hostname
                or any(c.isspace() for c in normalized)
            ):
                st.error("Enter a valid HTTP or HTTPS URL.")
                return

            features = extract_features(normalized)

            input_data = pd.DataFrame(
                [features]
            )[feature_names]

            probabilities = model.predict_proba(
                input_data
            )[0]

            phishing_index = list(
                model.classes_
            ).index(0)

            risk = float(
                probabilities[phishing_index] * 100
            )

            if risk >= 70:
                prediction = "Phishing"
                color = "#ef4444"

            elif risk >= 35:
                prediction = "Suspicious"
                color = "#f59e0b"

            else:
                prediction = "Likely Safe"
                color = "#00e5b0"

            if remember:
                # Do not store query strings or credentials.
                save_scan(
                    parsed.hostname,
                    prediction,
                    risk
                )

            st.session_state["scan_result"] = {
                "prediction": prediction,
                "risk": risk,
                "color": color,
                "features": features
            }

        except Exception as error:
            st.error(f"Unable to analyze URL: {error}")
            return

    result = st.session_state.get("scan_result")

    if result:
        prediction = result["prediction"]
        risk = result["risk"]
        color = result["color"]
        features = result["features"]

        col1, col2 = st.columns(2)

        with col1:
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risk,
                number={"suffix": "%"},
                title={"text": "ML Risk Score"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": color},
                    "steps": [
                        {
                            "range": [0, 35],
                            "color": "#123d32"
                        },
                        {
                            "range": [35, 70],
                            "color": "#554018"
                        },
                        {
                            "range": [70, 100],
                            "color": "#4c2028"
                        }
                    ]
                }
            ))

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#080d18",
                height=300
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:
            st.subheader("Analysis Result")

            if prediction == "Phishing":
                st.error("🚨 Potential Phishing URL")

            elif prediction == "Suspicious":
                st.warning("⚠️ Suspicious URL")

            else:
                st.success("🛡️ Likely Safe URL")

            st.metric(
                "Model Risk Score",
                f"{risk:.2f}%"
            )

            st.caption(
                "This score is a model estimate, "
                "not a calibrated probability "
                "or safety guarantee."
            )

        st.subheader("Security Feature Analysis")

        feature_table = pd.DataFrame(
            list(features.items()),
            columns=["Security Feature", "Value"]
        )

        st.dataframe(
            feature_table,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Scan Report",
            data=feature_table.to_csv(index=False),
            file_name="phishguard_report.csv",
            mime="text/csv"
        )


if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🛡️ PhishGuard AI</h1>
        <p>
        Intelligent Phishing URL Detection
        & Cyber Threat Analysis
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Saved Scans", len(history))

    c2.metric(
        "Phishing Detected",
        int((history["Prediction"] == "Phishing").sum())
    )

    c3.metric(
        "Likely Safe",
        int((history["Prediction"] == "Likely Safe").sum())
    )

    c4.metric(
        "Suspicious",
        int((history["Prediction"] == "Suspicious").sum())
    )

    st.divider()

    render_scanner()


elif page == "URL Scanner":

    st.title("🔍 URL Scanner")
    render_scanner()


elif page == "Scan History":

    st.title("📋 Scan History")

    if history.empty:
        st.info("No saved scans available.")

    else:
        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

        fig = px.pie(
            history,
            names="Prediction",
            hole=0.55,
            color="Prediction",
            color_discrete_map={
                "Phishing": "#ef4444",
                "Suspicious": "#f59e0b",
                "Likely Safe": "#00e5b0"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#080d18"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.download_button(
            "Export Scan History",
            history.to_csv(index=False),
            "scan_history.csv",
            "text/csv"
        )

        confirm = st.checkbox(
            "Confirm deletion of all saved scans"
        )

        if st.button(
            "Clear History",
            disabled=not confirm
        ):
            clear_history()
            st.rerun()


elif page == "ML Analytics":

    st.title("📊 Machine Learning Analytics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Accuracy",
        f"{metrics['accuracy']:.2%}"
    )

    c2.metric(
        "Precision",
        f"{metrics['precision']:.2%}"
    )

    c3.metric(
        "Recall",
        f"{metrics['recall']:.2%}"
    )

    c4.metric(
        "F1 Score",
        f"{metrics['f1_score']:.2%}"
    )

    st.caption(
        "Precision, recall and F1 refer "
        "to the phishing class."
    )

    st.subheader("Dataset Overview")

    a, b, c = st.columns(3)

    a.metric(
        "Total URLs",
        metrics["total_urls"]
    )

    b.metric(
        "Training Samples",
        metrics["training_samples"]
    )

    c.metric(
        "Testing Samples",
        metrics["testing_samples"]
    )

    st.subheader("Confusion Matrix")

    fig = px.imshow(
        metrics["confusion_matrix"],
        x=["Phishing", "Legitimate"],
        y=["Phishing", "Legitimate"],
        labels={
            "x": "Predicted Label",
            "y": "Actual Label"
        },
        text_auto=True,
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#080d18"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Feature Importance")

    importance = pd.DataFrame({
        "Feature": feature_names,
        "Importance": model.feature_importances_
    }).sort_values("Importance")

    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h"
    )

    fig.update_traces(
        marker_color="#00e5b0"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#080d18",
        height=600
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


elif page == "About Project":

    st.title("ℹ️ About PhishGuard AI")

    st.markdown("""
    ### Project Overview

    PhishGuard AI is a machine learning-based
    cybersecurity application that analyzes
    URL patterns to identify potential
    phishing threats.

    ### Technologies

    - Python
    - Streamlit
    - Scikit-learn
    - Random Forest Classifier
    - Pandas
    - Plotly
    - SQLite

    ### Dataset

    PhiUSIIL Phishing URL Dataset
    from UCI Machine Learning Repository.

    ### Developer

    **Kankala Pranay Chandra**

    B.Tech CSE (Cyber Security)

    Institute of Aeronautical Engineering

    ### Limitations

    This application analyzes URL text only.
    It does not visit submitted websites.

    Predictions are not guarantees of safety.
    Previously unseen phishing techniques
    may not be detected.

    ### GitHub

    https://github.com/pranaychandra06
    """)


st.divider()

st.caption(
    "© 2026 PhishGuard AI | "
    "Developed by Kankala Pranay Chandra"
)
