import json

def load_registry(path="models.json"):
    with open(path) as f:
        return json.load(f)

def list_models():
    return [m["name"] for m in load_registry()["models"]]

def pick(name=None):    
    reg = load_registry()
    if name:
        for m in reg["models"]:
            if m["name"] == name:
                return m["name"]
        return None
    return reg["default"]

if __name__ == "__main__":
    print("MODELS:", list_models())
    print("DEFAULT:", pick())
    print("PICK 9B:", pick("bonsai-2:9b"))                 