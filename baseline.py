from ask_bonsai import question, row, evidence_prompt
from datetime import time
import json
import sqlite3
import urllib.request

OLLAMA = "http://127.0.0.1:11434/api/generate"

def ask(model, prompt):
    data = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA, data=data, headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read())["response"]


def search(keyword):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?",(keyword,)).fetchone()

question = "What is frobnicate mode in Widgetlib v2?"
row = search("frobnicate")
evidence_prompt = "Use only this evidence to answer.\n Evidence:" + row[0] + "\n Question:" + question

for model in ["bonsai-2:4b","bonsai-2:9b"]:
    print(model, "| NO NOTEBOOK:", ask(model,question))
    print(model, "| WITH NOTEBOOK:", ask(model,evidence_prompt),"| SOURCE:", row[1])

    