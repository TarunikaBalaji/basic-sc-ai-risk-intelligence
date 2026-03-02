import pandas as pd


def extract_features(transactions):
    """
    transactions: list of dicts
    Required fields:
    {
        "value": float,
        "gas_used": float,
        "wallet": str,
        "type": "withdraw" or "other"
    }
    """

    if not transactions:
        raise ValueError("Empty transaction batch received.")

    df = pd.DataFrame(transactions)

    tx_count = len(df)

    avg_value = df["value"].mean()
    max_value = df["value"].max()

    gas_avg = df["gas_used"].mean()
    gas_dev = df["gas_used"].std() if tx_count > 1 else 0

    unique_wallets = df["wallet"].nunique()
    wallet_repeat_ratio = 1 - (unique_wallets / tx_count)

    withdrawal_count = len(df[df["type"] == "withdraw"])

    return {
        "tx_count": tx_count,
        "avg_value": float(avg_value),
        "max_value": float(max_value),
        "gas_avg": float(gas_avg),
        "gas_dev": float(gas_dev),
        "wallet_repeat_ratio": float(wallet_repeat_ratio),
        "withdrawal_count": float(withdrawal_count),
    }