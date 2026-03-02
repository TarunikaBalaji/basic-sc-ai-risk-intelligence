import numpy as np
import pandas as pd

def generate_data():
    np.random.seed(42)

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

    for col in ["tx_count", "avg_value", "gas_used", "withdrawals"]:
        data[col] = data[col].clip(lower=0)

    return data