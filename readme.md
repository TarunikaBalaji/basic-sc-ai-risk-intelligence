# BASIC-SC v2 — AI Risk Intelligence Microservice

## 👤 Module Owner
**Taruni** — AI Risk Intelligence Engineer  
BASIC-SC v2: Bio-Inspired Hybrid AI Adaptive Smart Contract Immune Architecture  

---

# 📌 Overview

This module implements the **Hybrid AI Risk Intelligence Engine** of BASIC-SC v2.

It is a production-style FastAPI microservice responsible for:

- Behavioral feature extraction from transaction batches
- Hybrid anomaly detection (ML + Statistical + Rule-based)
- Risk aggregation with explainable breakdown
- Confidence scoring
- Temporal anomaly validation
- Immune memory signature caching

This microservice serves as the **intelligence layer** between blockchain monitoring and zero-trust backend state transition logic.

---

# 🧠 Core Objective

To detect malicious or abnormal smart contract behavior in real-time using a hybrid AI-based risk scoring architecture.

The engine analyzes transaction patterns and outputs:

- `risk_score` (0–100)
- `confidence` (0–1)
- Feature-level breakdown
- Sustained anomaly indicator

---

# 🏗 Architecture Overview

The system consists of five core components:

```
Transaction Batch
        ↓
Feature Extraction
        ↓
Hybrid Risk Engine
    ↙       ↓       ↘
 ML Score  Stat Score  Rule Score
        ↓
Weighted Risk Aggregation
        ↓
Temporal Validation
        ↓
Immune Memory Check
        ↓
Final Risk Output
```

---

# 📂 Project Structure

```
BASIC_SC_PROJECT/
│
├── README.md
├── ai_microservice/
│   ├── feature_extractor.py
│   ├── risk_engine.py
│   ├── temporal_logic.py
│   ├── immune_memory.py
│   ├── main.py
│   └── requirements.txt
│
└── basic_sc_ai/   (research simulation & evaluation module)
```

---

# 🔍 Feature Engineering

The feature extractor processes transaction batches containing:

```json
{
  "value": float,
  "gas_used": float,
  "wallet": "address",
  "type": "withdraw" | "other"
}
```

### Extracted Features

- Transaction count
- Average transaction value
- Maximum transaction value
- Average gas usage
- Gas deviation
- Unique wallet count
- Wallet repetition ratio
- Withdrawal frequency

These form the behavioral vector used for anomaly detection.

---

# 🤖 Hybrid Risk Engine

The risk score is computed using three detection layers:

## 1️⃣ Machine Learning Layer
- Isolation Forest
- Trained on baseline behavior
- Outputs anomaly score (0–1)

## 2️⃣ Statistical Deviation Layer
- Based on scaled feature deviation
- Detects sudden spikes

## 3️⃣ Rule-Based Engine
Hardcoded attack indicators:
- High withdrawal bursts
- Wallet repetition anomalies
- Extreme gas deviation

---

# 🧮 Risk Aggregation Formula

```
Risk = w1(ML) + w2(Stat) + w3(Rule)
```

Default weights:

- ML → 45%
- Statistical → 25%
- Rule-based → 30%

Final risk score is normalized to a 0–100 scale.

---

# 📊 Confidence Scoring

Confidence is computed based on agreement between detection layers:

```
Confidence = 1 - variance(ML, Stat, Rule)
```

Higher agreement → Higher confidence.

---

# ⏱ Temporal Validation

To prevent false positives:

- Risk must exceed threshold (default: 60)
- Sustained for N consecutive windows (default: 3)

Only then is anomaly marked as sustained.

---

# 🧬 Immune Memory

Implements signature-based anomaly memory:

- Hashes behavioral feature patterns
- Stores confirmed anomaly signatures
- Boosts detection speed for recurring exploit structures

This simulates an adaptive immune response.

---

# 🚀 API Interface

### Endpoint

```
POST /compute-risk
```

### Example Input

```json
[
  {"value": 5, "gas_used": 25000, "wallet": "A", "type": "withdraw"},
  {"value": 6, "gas_used": 26000, "wallet": "A", "type": "withdraw"},
  {"value": 7, "gas_used": 30000, "wallet": "B", "type": "withdraw"}
]
```

### Example Output

```json
{
  "risk_score": 70,
  "confidence": 0.78,
  "feature_breakdown": {
    "ml_score": 1.0,
    "stat_score": 1.0,
    "rule_score": 0.0
  },
  "sustained_anomaly": false
}
```

---

# 🧪 Research Validation (basic_sc_ai module)

Separate research module evaluates:

- Confusion Matrix
- Precision
- Recall
- F1-Score
- Detection latency
- Baseline vs Protected loss
- Damage reduction %

This validates hybrid detection effectiveness experimentally.

---

# 🔧 Installation & Running

## Install dependencies

```bash
pip install -r ai_microservice/requirements.txt
```

## Start server

```bash
cd ai_microservice
uvicorn main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 🔗 Integration Role in BASIC-SC

This microservice connects to:

- Blockchain Monitoring Engine (Member 3)
- Zero-Trust State Controller
- Adaptive Smart Contract (Member 1)
- Research Dashboard (Member 4)

It returns risk signals that determine smart contract state transitions.

---

# 📌 Contribution Scope

This module fulfills:

- AI Microservice implementation
- Hybrid Risk Scoring Formula
- Feature Engineering Pipeline
- ML Anomaly Detection
- Statistical Detection
- Rule-Based Detection
- Confidence Estimation
- Temporal Validation
- Immune Memory Design
- Research Evaluation Support

---

# 🎯 Final Status

AI Risk Intelligence Module — **Complete**

This module forms the adaptive intelligence layer of BASIC-SC v2 and is ready for backend integration.

---