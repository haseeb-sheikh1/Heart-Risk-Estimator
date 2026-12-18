# Heart Risk Estimator

An educational machine learning web application that estimates the probability of the HeartDisease dataset label using Logistic Regression.

## Features

- Interactive heart risk estimation form
- 11 patient input features
- Probability percentage and risk classification
- Logistic Regression model
- Responsive, compact medical-style interface
- FastAPI backend
- Saved trained model
- Model performance metrics

## Technology Stack

- Python
- Scikit-learn
- Pandas and NumPy
- FastAPI
- HTML, CSS and JavaScript
- Joblib
- Uvicorn

## Project Structure

```text
Heart-Risk-Estimator/
├── api/          # Backend API
├── artifacts/    # Trained model and form options
├── data/         # Training and testing datasets
├── doc/          # Documentation
├── ml/           # Model training script
├── static/       # Frontend files
├── requirements.txt
├── vercel.json
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14
- PowerShell or a terminal

### Installation

Clone the repository.

```powershell
git clone https://github.com/haseeb-sheikh1/Heart-Risk-Estimator.git
cd Heart-Risk-Estimator
```

Create and activate a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies.

```powershell
python -m pip install -r requirements.txt
```

Start the application.

```powershell
uvicorn api.main:app --reload
```

Open https://heart-risk-estimator-blush.vercel.app/

## How It Works

1. The user enters patient measurements.
2. JavaScript sends the inputs to the FastAPI backend.
3. The saved preprocessing pipeline transforms the inputs.
4. Logistic Regression calculates a probability.
5. The application displays the percentage and classification.

## Model Performance

The developer guide reports the following results on one held-out test split.

| Metric | Score |
|---|---:|
| Accuracy | 89.7% |
| Precision | 88.1% |
| Recall | 94.1% |
| F1 Score | 91.0% |
| ROC AUC | 93.6% |

Classification threshold — 45%.

## Retraining

The trained model is included. To retrain it:

```powershell
python ml/train.py
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check service status |
| GET | `/api/options` | Retrieve form options |
| POST | `/api/predict` | Generate an estimate |
| GET | `/docs` | Interactive API documentation |

## Documentation

- [Feature Guide](doc/FEATURE_GUIDE.md)
- [Deployment Guide](doc/README.md)

## Disclaimer

This project is for educational purposes only. Its predictions are not clinically validated and should not be used for medical diagnosis or treatment decisions.

## Contributors

- Haseeb Sheikh
