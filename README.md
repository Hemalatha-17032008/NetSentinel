# 🛡️ NetSentinel

### Machine Learning-Based Network Intrusion Detection System

NetSentinel is a Python-based network intrusion detection project that uses machine learning to classify network traffic and identify unusual traffic patterns.

## Features

- Network traffic preprocessing
- Random Forest-based malicious traffic classification
- Isolation Forest-based anomaly detection
- Threat assessment and prediction
- Interactive Streamlit dashboard
- Traffic analytics and visualizations
- CSV threat report download

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest
- Isolation Forest
- Streamlit
- Plotly
- Joblib

## Dataset

This project uses the CIC-IDS2017 dataset.

Dataset source: https://www.unb.ca/cic/datasets/ids-2017.html

Download the MachineLearningCSV dataset and extract its CSV files into the `dataset/` directory.

## Project Structure

```text
NetSentinel/
│
├── dataset/
├── models/
├── src/
│   ├── inspect_dataset.py
│   ├── preprocessing.py
│   ├── verify_dataset.py
│   ├── train_model.py
│   ├── anomaly_detection.py
│   └── prediction.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd NetSentinel
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

1. Download and extract the dataset into `dataset/`.
2. Run preprocessing:

```bash
python src/preprocessing.py
```

3. Train the Random Forest model:

```bash
python src/train_model.py
```

4. Train the Isolation Forest model:

```bash
python src/anomaly_detection.py
```

5. Launch the dashboard:

```bash
python -m streamlit run app.py
```

## Initial Model Results

Random Forest evaluation on the initial random test split:

| Metric | Result |
|---|---:|
| Accuracy | 99.85% |
| Precision | 99.73% |
| Recall | 99.52% |
| F1 Score | 99.63% |

These are preliminary dataset-based results, not a guarantee of real-world detection performance.

## Important Notes

- The dashboard analyzes a memory-efficient sample of the dataset.
- Isolation Forest currently uses a small initial training sample.
- Anomaly detection results indicate unusual patterns, not confirmed attacks.
- The project is intended for defensive network security research and learning.

## Author

Computer Science Engineering Student

**Project:** NetSentinel  
**Domain:** Machine Learning and Cybersecurity