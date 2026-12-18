from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
NUM = ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak"]
CAT = ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]
PASSTHROUGH = ["FastingBS", "Chol_missing"]


def main():
    df = pd.read_csv(ROOT / "data/heart.csv")
    # Zero denotes an unavailable measurement in these two columns.
    df[["Cholesterol", "RestingBP"]] = df[["Cholesterol", "RestingBP"]].replace(0, np.nan)
    df["Chol_missing"] = df["Cholesterol"].isna().astype(int)
    X = df.drop(columns="HeartDisease")
    y = df["HeartDisease"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    prep = ColumnTransformer([
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUM),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT),
        ("pass", "passthrough", PASSTHROUGH),
    ])
    pipeline = Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=2000, random_state=42))])
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    search = GridSearchCV(pipeline, {"clf__C": [0.01, 0.03, 0.1, 0.3, 1, 3, 10]}, cv=cv, scoring="f1")
    search.fit(X_train, y_train)
    model = search.best_estimator_
    # Threshold selection uses training out-of-fold predictions only.
    oof = cross_val_predict(model, X_train, y_train, cv=cv, method="predict_proba")[:, 1]
    candidates = []
    for t in np.arange(0.05, 1.0, 0.05):
        pred = oof >= t
        if recall_score(y_train, pred) >= 0.90:
            candidates.append((precision_score(y_train, pred, zero_division=0), float(t)))
    threshold = max(candidates)[1]
    prob = model.predict_proba(X_test)[:, 1]
    pred = prob >= threshold
    metrics = dict(accuracy=accuracy_score(y_test, pred), precision=precision_score(y_test, pred),
                   recall=recall_score(y_test, pred), f1=f1_score(y_test, pred), auc=roc_auc_score(y_test, prob))
    numeric = {}
    for col in NUM:
        s = df[col].dropna()
        numeric[col] = {"min": float(s.min()), "max": float(s.max()), "default": float(s.median())}
    categorical = {col: sorted(df[col].unique().tolist()) for col in CAT + ["FastingBS"]}
    options = {"categorical": categorical, "numeric": numeric, "threshold": threshold, "metrics": metrics}
    out = ROOT / "artifacts"
    out.mkdir(exist_ok=True)
    joblib.dump({"model": model, "threshold": threshold}, out / "heart_model.joblib")
    (out / "options.json").write_text(json.dumps(options, indent=2), encoding="utf-8")
    print("Best C:", search.best_params_, "Threshold:", threshold, "Test metrics:", metrics)


if __name__ == "__main__":
    main()
