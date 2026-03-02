import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
from data_simulation import generate_data
from risk_engine import compute_risk
from state_machine import determine_state
from evaluation import evaluate

# =====================================================
# 1️⃣ Generate Data
# =====================================================

data = generate_data()

# =====================================================
# 2️⃣ Compute Risk & Confidence
# =====================================================

risk_scores, confidence = compute_risk(data)

data["risk_score"] = risk_scores
data["confidence"] = confidence

# =====================================================
# 3️⃣ Determine FSM States
# =====================================================

data["state"] = [
    determine_state(r, c) for r, c in zip(risk_scores, confidence)
]

data["predicted"] = data["state"].apply(lambda x: 1 if x != "NORMAL" else 0)

# =====================================================
# 4️⃣ Evaluation Metrics
# =====================================================

evaluate(data["label"], data["predicted"])

# =====================================================
# 5️⃣ Damage Reduction Experiment
# =====================================================

baseline_loss = sum(data[data["label"] == 1]["withdrawals"])

protected = data.copy()

# EMERGENCY → allow only 20% withdrawals
protected.loc[protected["state"] == "EMERGENCY", "withdrawals"] *= 0.2

# SUSPICION → allow 60%
protected.loc[protected["state"] == "SUSPICION", "withdrawals"] *= 0.6

protected_loss = sum(protected[protected["label"] == 1]["withdrawals"])

damage_reduction = ((baseline_loss - protected_loss) / baseline_loss) * 100

print("\nBaseline Loss:", round(baseline_loss, 2))
print("Protected Loss:", round(protected_loss, 2))
print("Damage Reduction %:", round(damage_reduction, 2))

# =====================================================
# 6️⃣ Save Results
# =====================================================

data.to_csv("experiment_results.csv", index=False)

with open("results_summary.txt", "w") as f:
    f.write("CONFUSION MATRIX:\n")
    f.write(str(confusion_matrix(data["label"], data["predicted"])))
    f.write("\n\nBaseline Loss: " + str(round(baseline_loss, 2)))
    f.write("\nProtected Loss: " + str(round(protected_loss, 2)))
    f.write("\nDamage Reduction %: " + str(round(damage_reduction, 2)))

# =====================================================
# 7️⃣ Risk Timeline Plot
# =====================================================

plt.figure(figsize=(12,6))
plt.plot(data["risk_score"], label="Risk Score")
plt.axhline(50, linestyle="--", label="Suspicion Threshold")
plt.axhline(70, linestyle="--", label="Emergency Threshold")
plt.title("Risk Score Timeline")
plt.xlabel("Block")
plt.ylabel("Risk (0-100)")
plt.legend()
plt.show()

# =====================================================
# 8️⃣ Risk Distribution Plot
# =====================================================

plt.figure(figsize=(6,4))
plt.hist(data["risk_score"], bins=30)
plt.title("Risk Score Distribution")
plt.xlabel("Risk Score")
plt.ylabel("Frequency")
plt.show()

print("\nAI IMMUNE SYSTEM COMPLETE 🚀")