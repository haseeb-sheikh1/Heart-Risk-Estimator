# Heart Risk Estimator — Developer guide

## Overview

Heart Risk Estimator is an educational binary classification app. It estimates the dataset's HeartDisease label from eleven inputs. It does not predict a future event or provide a diagnosis.

## Run locally

Use Python 3.14 and run from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python ml/train.py
uvicorn api.main:app --reload
```

Open http://127.0.0.1:8000. Training is optional because the model and options are already included. If port 8000 is occupied, use `--port 8001`.

## Files

- `data/heart.csv` is the original input and target data.
- `data/heart_test.csv` is an exported copy of the held-out rows, with original values.
- `ml/train.py` trains and evaluates the pipeline.
- `artifacts/heart_model.joblib` contains the fitted pipeline and threshold.
- `artifacts/options.json` holds form ranges, categories and test metrics.
- `api/main.py` validates requests and serves predictions and static files.
- `static/` contains the browser interface.
- `FEATURE_GUIDE.md` explains the measurements in everyday language.

## Training and evaluation

The script replaces zero cholesterol and resting blood pressure with missing values. It creates Chol_missing from missing cholesterol. The target is HeartDisease. A stratified 80/20 split with random_state=42 produces 734 training rows and 184 test rows.

Numeric inputs are filled using training medians and standardized. Categories are one-hot encoded with the first category dropped. FastingBS and Chol_missing pass through unchanged. A logistic regression classifier is tuned over C with five-fold stratified cross-validation using F1.

The selected estimator produces out-of-fold training probabilities. The script compares thresholds in increments of 0.05 and chooses the highest precision among those with recall at least 0.90. C is selected using the training set before these predictions are generated, so the threshold selection is not fully nested. The held-out test set is used for final evaluation only.

The included model uses threshold 0.45. Held-out accuracy is 0.897, precision 0.881, recall 0.941, F1 0.910 and ROC AUC 0.936. These results describe one split and do not establish clinical validity.

## Request flow

1. The browser fetches GET /api/options and builds the form.
2. POST /api/predict validates the eleven fields using Pydantic.
3. Null cholesterol becomes NaN and sets Chol_missing to 1. Otherwise the flag is 0.
4. The saved pipeline transforms the row and returns the probability for class 1.
5. The API compares the probability with the saved threshold and returns the label.

GET /api/health returns the service status. The model and options load during application startup. The browser uses relative URLs.

## Testing

Use the API documentation at /docs to submit sample predictions and inspect validation responses.

For manual evaluation, use rows from heart_test.csv. HeartDisease is the actual label and should be omitted from prediction requests. Convert zero cholesterol to null. The API expects numeric RestingBP directly, while training treats zero as missing, so take care with the one zero BP row when comparing results.

## Deployment

Import the project root into Vercel and include artifacts in the repository. The configuration routes API requests to the Python entry point and maps static paths. Check the deployed home page, CSS, JavaScript and /api/health. Deployment has not been verified on Vercel.

Keep the scikit-learn version identical during training and serving. Use the pinned requirements and a compatible Python runtime. Retrain in the target environment if versions must change. Only load trusted joblib files.

## Maintenance

After changing the dataset or training code, run training and review the new metrics and options. Commit both generated artifacts together. The exported test CSV corresponds to the current split and should be regenerated if the dataset or split changes.

## Connection to Lab 07

Logistic regression builds a weighted score from the inputs and applies the sigmoid to produce a probability between 0 and 1. Training minimizes a regularized log loss using the solver in scikit-learn. The default solver uses numerical optimization.

The lab uses a threshold of 0.5 in examples. This project selects 0.45 using training predictions and a recall requirement. Changing the threshold changes the predicted labels and the confusion matrix. Accuracy measures overall correctness, precision measures the share of predicted positives that are correct, and recall measures the share of actual positives found. F1 combines precision and recall. ROC AUC summarizes ranking across thresholds.

The project adds a pipeline to handle missing values, scaling and category encoding. Five-fold cross-validation compares values of C, which controls regularization strength. Smaller C means stronger regularization.
