from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal
import json

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, FiniteFloat

ROOT = Path(__file__).resolve().parents[1]


@asynccontextmanager
async def lifespan(app):
    app.state.bundle = joblib.load(ROOT / "artifacts/heart_model.joblib")
    app.state.options = json.loads((ROOT / "artifacts/options.json").read_text(encoding="utf-8"))
    yield


app = FastAPI(title="Heart Risk Estimator", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST"], allow_headers=["*"])


class Patient(BaseModel):
    model_config = ConfigDict(extra="forbid")
    Age: int
    Sex: Literal["M", "F"]
    ChestPainType: Literal["ASY", "ATA", "NAP", "TA"]
    RestingBP: FiniteFloat
    Cholesterol: FiniteFloat | None
    FastingBS: Literal[0, 1]
    RestingECG: Literal["Normal", "ST", "LVH"]
    MaxHR: FiniteFloat
    ExerciseAngina: Literal["Y", "N"]
    Oldpeak: FiniteFloat
    ST_Slope: Literal["Up", "Flat", "Down"]


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/options")
def options():
    return app.state.options


@app.post("/api/predict")
def predict(patient: Patient):
    row = patient.model_dump()
    missing = row["Cholesterol"] is None
    if missing:
        row["Cholesterol"] = np.nan
    row["Chol_missing"] = int(missing)
    try:
        probability = float(app.state.bundle["model"].predict_proba(pd.DataFrame([row]))[0, 1])
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=422, detail="Unable to evaluate these measurements.") from exc
    threshold = float(app.state.bundle["threshold"])
    return {"probability": probability, "label": "High risk" if probability >= threshold else "Lower risk",
            "threshold": threshold, "note": "Educational model estimate only. This is not a diagnosis."}


@app.get("/")
def home():
    return FileResponse(ROOT / "static/index.html")


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
