import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def compute_risk(data):
    X = data.drop("label", axis=1)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = IsolationForest(contamination=0.25, random_state=42)
    model.fit(X_scaled)

    ml_scores = model.decision_function(X_scaled)
    ml_scores = (ml_scores - ml_scores.min()) / (ml_scores.max() - ml_scores.min())
    ml_scores = 1 - ml_scores

    z_scores = np.abs((X_scaled - np.mean(X_scaled, axis=0)) / np.std(X_scaled, axis=0))
    stat_scores = np.mean(z_scores, axis=1)
    stat_scores = (stat_scores - stat_scores.min()) / (stat_scores.max() - stat_scores.min())

    rule_scores = []

    for i in range(len(data)):
        score = 0
        if data["withdrawals"][i] > 18:
            score += 0.4
        if data["tx_count"][i] > 45:
            score += 0.3
        if data["gas_used"][i] > 34000:
            score += 0.3
        rule_scores.append(min(score, 1))

    rule_scores = np.array(rule_scores)

    risk_raw = (0.45 * ml_scores) + (0.25 * stat_scores) + (0.30 * rule_scores)
    risk_scores = risk_raw * 100

    confidence = 1 - np.var(np.vstack([ml_scores, stat_scores, rule_scores]), axis=0)

    return risk_scores, confidence