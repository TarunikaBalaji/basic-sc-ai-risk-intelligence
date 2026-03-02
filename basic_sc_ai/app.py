import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix

np.random.seed(42)

# =====================================================
# 1️⃣ REALISTIC DATA GENERATION (Overlapping Distributions)
# =====================================================

normal_size = 500
attack_size = 120

normal_data = pd.DataFrame({
    "tx_count": np.random.normal(25, 8, normal_size),
    "avg_value": np.random.normal(3, 1, normal_size),
    "gas_used": np.random.normal(25000, 4000, normal_size),
    "withdrawals": np.random.normal(8, 4, normal_size),
})
normal_data["label"] = 0

attack_data = pd.DataFrame({
    "tx_count": np.random.normal(40, 12, attack_size),
    "avg_value": np.random.normal(6, 2, attack_size),
    "gas_used": np.random.normal(32000, 6000, attack_size),
    "withdrawals": np.random.normal(18, 7, attack_size),
})
attack_data["label"] = 1

data = pd.concat([normal_data, attack_data]).reset_index(drop=True)

# Remove negative values
for col in ["tx_count", "avg_value", "gas_used", "withdrawals"]:
    data[col] = data[col].clip(lower=0)

# =====================================================
# 2️⃣ FEATURE SCALING
# =====================================================

X = data.drop("label", axis=1)
y = data["label"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# =====================================================
# 3️⃣ ML ANOMALY MODEL (Isolation Forest)
# =====================================================

model = IsolationForest(contamination=0.25, random_state=42)
model.fit(X_scaled)

ml_scores = model.decision_function(X_scaled)
ml_scores = (ml_scores - ml_scores.min()) / (ml_scores.max() - ml_scores.min())
ml_scores = 1 - ml_scores  # Higher = more risky

# =====================================================
# 4️⃣ STATISTICAL DEVIATION SCORE
# =====================================================

z_scores = np.abs((X_scaled - np.mean(X_scaled, axis=0)) / np.std(X_scaled, axis=0))
stat_scores = np.mean(z_scores, axis=1)
stat_scores = (stat_scores - stat_scores.min()) / (stat_scores.max() - stat_scores.min())

# =====================================================
# 5️⃣ RULE ENGINE (Stronger Contribution)
# =====================================================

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

# =====================================================
# 6️⃣ HYBRID RISK FORMULA (Rebalanced Weights)
# =====================================================

risk_raw = (0.45 * ml_scores) + (0.25 * stat_scores) + (0.30 * rule_scores)
risk_scores = risk_raw * 100

data["risk_score"] = risk_scores

# =====================================================
# 7️⃣ CONFIDENCE SCORE (Model Agreement)
# =====================================================

confidence = 1 - np.var(np.vstack([ml_scores, stat_scores, rule_scores]), axis=0)
data["confidence"] = confidence

# =====================================================
# 8️⃣ FSM STATE MACHINE (Tuned Thresholds)
# =====================================================

def state_machine(risk, confidence):
    if risk > 70 and confidence > 0.40:
        return "EMERGENCY"
    elif risk > 50 and confidence > 0.30:
        return "SUSPICION"
    else:
        return "NORMAL"

data["state"] = [
    state_machine(r, c) for r, c in zip(data["risk_score"], data["confidence"])
]

data["predicted"] = data["state"].apply(lambda x: 1 if x != "NORMAL" else 0)

# =====================================================
# 9️⃣ EVALUATION
# =====================================================

print("\nCONFUSION MATRIX:\n")
print(confusion_matrix(y, data["predicted"]))

print("\nCLASSIFICATION REPORT:\n")
print(classification_report(y, data["predicted"]))

# =====================================================
# 🔟 DAMAGE REDUCTION EXPERIMENT
# =====================================================

baseline_loss = sum(data[data["label"] == 1]["withdrawals"])

protected_data = data.copy()

# In EMERGENCY → allow only 20% withdrawals
protected_data.loc[protected_data["state"] == "EMERGENCY", "withdrawals"] *= 0.2

# In SUSPICION → allow 60%
protected_data.loc[protected_data["state"] == "SUSPICION", "withdrawals"] *= 0.6

protected_loss = sum(protected_data[protected_data["label"] == 1]["withdrawals"])

damage_reduction = ((baseline_loss - protected_loss) / baseline_loss) * 100

print("\nBaseline Loss:", round(baseline_loss, 2))
print("Protected Loss:", round(protected_loss, 2))
print("Damage Reduction %:", round(damage_reduction, 2))

# =====================================================
# 1️⃣1️⃣ VISUALIZATIONS
# =====================================================

plt.figure(figsize=(12,6))
plt.plot(data["risk_score"], label="Risk Score")
plt.axhline(50, color='orange', linestyle='--', label="Suspicion Threshold")
plt.axhline(70, color='red', linestyle='--', label="Emergency Threshold")
plt.title("Risk Score Timeline")
plt.xlabel("Block")
plt.ylabel("Risk (0-100)")
plt.legend()
plt.show()

plt.figure(figsize=(6,4))
plt.bar(["Baseline", "Protected"], [baseline_loss, protected_loss])
plt.title("Damage Reduction Comparison")
plt.ylabel("Total Withdrawals")
plt.show()

print("\nAI IMMUNE SYSTEM EXECUTION COMPLETE 🚀")