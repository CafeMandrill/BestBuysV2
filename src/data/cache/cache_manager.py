# src/data/cache_manager.py

import os
import pickle
from datetime import datetime, timedelta

CACHE_DIR = "data/cache"

os.makedirs(CACHE_DIR, exist_ok=True)


def _path(key: str):
    return os.path.join(CACHE_DIR, f"{key}.pkl")


def get_cache(key: str, max_age_hours: int = 24):
    path = _path(key)

    if not os.path.exists(path):
        return None

    age = datetime.now() - datetime.fromtimestamp(os.path.getmtime(path))
    if age > timedelta(hours=max_age_hours):
        return None

    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except:
        return None


def set_cache(key: str, data):
    path = _path(key)

    with open(path, "wb") as f:
        pickle.dump(data, f)


def clear_cache():
    for f in os.listdir(CACHE_DIR):
        os.remove(os.path.join(CACHE_DIR, f))