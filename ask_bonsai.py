import json
import sqlite3
import urllib.request

OLLAMA = "http://127.0.0.1:11434/api/generate"
MODEL = "bonsai-2:4b"

def ask_ollama(prompt):
    data = json.dumps({"model": MODEL, "prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read())["response"]

def search(question):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?", (question,)).fetchone()

question = "What is frobnicate mode in WidgetLib v2?"

print("--- WITHOUT notebook ---")
print(ask_ollama(question))

row = search("frobnicate")
print("--- WITH notebook ---")
if row:
    evidence_prompt = "Use only this evidence to answer.\nEvidence: " + row[0] + "\nQuestion: " + question
    print(ask_ollama(evidence_prompt))
    print("SOURCE:", row[1])
