from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import numpy as np

from feature_extractor import extract_features
from risk_engine import HybridRiskEngine
from temporal_logic import TemporalValidator
from immune_memory import ImmuneMemory


# ---------- FastAPI App ----------
app = FastAPI(title="BASIC-SC AI Microservice")


# ---------- Models ----------
class Transaction(BaseModel):
    value: float
    gas_used: float
    wallet: str
    type: str


# ---------- Initialize Components ----------
risk_engine = HybridRiskEngine()
temporal_validator = TemporalValidator(window_size=3, threshold=60)
immune_memory = ImmuneMemory()

# Dummy training (baseline behavior simulation)
dummy_training = np.random.rand(200, 7)
risk_engine.train_baseline(dummy_training)


# ---------- API Endpoint ----------
@app.post("/compute-risk")
def compute_risk(transactions: List[Transaction]):

    tx_list = [tx.dict() for tx in transactions]

    features = extract_features(tx_list)

    risk_score, confidence, breakdown = risk_engine.compute_risk(features)

    # Immune memory boost
    if immune_memory.check(features):
        risk_score = min(risk_score + 10, 100)

    # Temporal validation
    sustained = temporal_validator.update(risk_score)

    if sustained:
        immune_memory.store(features)

    return {
        "risk_score": round(risk_score, 2),
        "confidence": round(confidence, 3),
        "feature_breakdown": breakdown,
        "sustained_anomaly": sustained
    }