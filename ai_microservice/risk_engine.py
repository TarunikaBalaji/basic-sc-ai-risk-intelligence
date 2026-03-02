import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


class HybridRiskEngine:

    def __init__(self):
        self.scaler = StandardScaler()
        self.model = IsolationForest(contamination=0.15, random_state=42)
        self.is_trained = False

    def train_baseline(self, feature_matrix):
        scaled = self.scaler.fit_transform(feature_matrix)
        self.model.fit(scaled)
        self.is_trained = True

    def compute_risk(self, features_dict):

        if not self.is_trained:
            raise RuntimeError("Model not trained.")

        feature_vector = np.array(list(features_dict.values())).reshape(1, -1)

        scaled = self.scaler.transform(feature_vector)

        # ---------- ML Score ----------
        ml_raw = self.model.decision_function(scaled)[0]
        ml_score = 1 - ml_raw
        ml_score = float(np.clip(ml_score, 0, 1))

        # ---------- Statistical Score ----------
        stat_score = float(min(np.mean(np.abs(scaled)) / 3, 1))

        # ---------- Rule Engine ----------
        rule_score = 0.0

        if features_dict["withdrawal_count"] > 15:
            rule_score += 0.4

        if features_dict["wallet_repeat_ratio"] > 0.6:
            rule_score += 0.3

        if features_dict["gas_dev"] > 8000:
            rule_score += 0.3

        rule_score = min(rule_score, 1)

        # ---------- Hybrid Aggregation ----------
        risk_raw = (0.45 * ml_score) + (0.25 * stat_score) + (0.30 * rule_score)
        risk_score = float(min(risk_raw * 100, 100))

        # ---------- Confidence ----------
        confidence = float(1 - np.var([ml_score, stat_score, rule_score]))
        confidence = max(min(confidence, 1), 0)

        breakdown = {
            "ml_score": round(ml_score, 3),
            "stat_score": round(stat_score, 3),
            "rule_score": round(rule_score, 3)
        }

        return risk_score, confidence, breakdown