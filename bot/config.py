import os
from dotenv import load_dotenv

def load_config():
    load_dotenv()
    config = {
        "API_KEY": os.getenv("BITGET_API_KEY"),
        "API_SECRET": os.getenv("BITGET_SECRET_KEY"),
        "API_PASSWORD": os.getenv("BITGET_PASSPHRASE"),
        "DRY_RUN": os.getenv("DRY_RUN", "true").lower() == "true",
        "PAIR": os.getenv("PAIR", "BTC/USDT"),
        "BUDGET": float(os.getenv("BUDGET", "30"))
    }
    missing = [k for k, v in config.items() if v is None]
    if missing:
        raise ValueError(f"Missing config/env vars: {missing}")
    return config
