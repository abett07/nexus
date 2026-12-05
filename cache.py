import json
import os

CACHE_FILE = "cache.json"

def load_cache():
    if not os.path.exists(CACHE_FILE):
        return {}
    with open(CACHE_FILE) as f:
        return json.load(f)

def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f, indent=2)

def get_cached(question):
    key = question.lower().strip()
    return load_cache().get(key)

def put_cached(question, answer, source, model):
    key = question.lower().strip()
    cache = load_cache()
    cache[key] = {"answer": answer, "source": source, "model": model}
    save_cache(cache)