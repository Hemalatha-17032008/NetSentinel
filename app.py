

import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(
    page_title="NetSentinel | Network Security",
    page_icon="🛡️",
    layout="wide"
)

# -------------------------------
# HEADER
# -------------------------------

st.title("🛡️ NetSentinel")
st.caption("Machine Learning-Based Network Intrusion Detection System")
st.divider()

# -------------------------------
# LOAD MODELS
# -------------------------------

@st.cache_resource
def load_models():
    rf = joblib.load("models/random_forest_model.pkl")
    iso = joblib.load("models/isolation_forest_model.pkl")
    return rf, iso

# -------------------------------
# MEMORY-FRIENDLY DATA SAMPLING
# -------------------------------

@st.cache_data
def load_sample():

    chunks = []

    for chunk in pd.read_csv(
        "dataset/processed_dataset.csv",
        chunksize=100000
    ):
        sample = chunk.sample(
            n=min(100, len(chunk)),
            random_state=42
        )
        chunks.append(sample)

    return pd.concat(chunks, ignore_index=True)

rf_model, iso_model = load_models()
data = load_sample()

# -------------------------------
# PREPROCESSING
# -------------------------------

X = data.drop(columns=["Label"])

X = X.apply(pd.to_numeric, errors="coerce")
X = X.replace([np.inf, -np.inf], np.nan)

valid = X.notna().all(axis=1)

X = X.loc[valid]
actual = data.loc[valid, "Label"]

# -------------------------------
# PREDICTIONS
# -------------------------------

rf_predictions = rf_model.predict(X)
iso_predictions = iso_model.predict(X)

total = len(X)

normal = int((actual == 0).sum())
malicious = int((actual == 1).sum())

predicted_malicious = int((rf_predictions == 1).sum())
anomalies = int((iso_predictions == -1).sum())

# -------------------------------
# TRAFFIC OVERVIEW
# -------------------------------

st.subheader("📊 Network Traffic Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Records Analyzed", total)
c2.metric("Actual Normal Traffic", normal)
c3.metric("Actual Malicious Traffic", malicious)
c4.metric("Anomalies Detected", anomalies)

st.divider()

# -------------------------------
# TRAFFIC CHARTS
# -------------------------------

st.subheader("📈 Traffic Analysis")

left, right = st.columns(2)

with left:
    st.write("Actual Dataset Distribution")

    actual_chart = pd.DataFrame({
        "Traffic Type": ["Normal", "Malicious"],
        "Records": [normal, malicious]
    })

    st.bar_chart(
        actual_chart,
        x="Traffic Type",
        y="Records"
    )

with right:
    st.write("Random Forest Predictions")

    prediction_chart = pd.DataFrame({
        "Traffic Type": ["Normal", "Malicious"],
        "Records": [
            int((rf_predictions == 0).sum()),
            predicted_malicious
        ]
    })

    st.bar_chart(
        prediction_chart,
        x="Traffic Type",
        y="Records"
    )

st.divider()

# -------------------------------
# ANOMALY DETECTION
# -------------------------------

st.subheader("🔍 Anomaly Detection")

a1, a2 = st.columns(2)

a1.metric("Normal Patterns", int((iso_predictions == 1).sum()))
a2.metric("Unusual Patterns", anomalies)

st.info(
    "Isolation Forest identifies unusual traffic patterns. "
    "An anomaly is not automatically a confirmed cyberattack."
)

st.divider()

# -------------------------------
# THREAT ANALYSIS
# -------------------------------

st.subheader("🚨 Threat Analysis")

results = pd.DataFrame({
    "Actual Traffic": [
        "Malicious" if value == 1 else "Normal"
        for value in actual
    ],
    "Random Forest": [
        "Malicious" if value == 1 else "Normal"
        for value in rf_predictions
    ],
    "Isolation Forest": [
        "Anomaly" if value == -1 else "Normal"
        for value in iso_predictions
    ]
})

results["Threat Assessment"] = [
    "HIGH RISK" if rf == 1
    else "REVIEW REQUIRED" if iso == -1
    else "LOW RISK"
    for rf, iso in zip(rf_predictions, iso_predictions)
]

st.dataframe(
    results,
    use_container_width=True,
    height=350
)

# -------------------------------
# DOWNLOAD REPORT
# -------------------------------

st.subheader("📥 Download Analysis Report")

csv = results.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="NetSentinel_Threat_Report.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "NetSentinel | AI-Powered Network Security Monitoring | "
    "CIC-IDS2017 Dataset"
)
