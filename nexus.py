from importlib.abc import MetaPathFinder
from baseline import model
from ast import keyword
from ask_bonsai import question, evidence_prompt
import json
import sqlite3
import sys
import urllib.request

from registry import pick

OLLAMA = "http://127.0.0.1:11434/api/generate"

def search(keyword):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?", (keyword,)).fetchone()


def ask(model, prompt):
    data = json.dumps({"model":model,"prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read())["response"] 

question = sys.argv[1]
keyword = sys.argv[2] if len(sys.argv) > 2 else "frobnicate"
model = pick()
row = search(keyword)
if row is None:
    print("No evidence in notebook, Answer without notebook:")
    print(ask(model, question))

else:
    prompt = "Use only this evidense to answer.\n Evidence:" + row[0] + "\nQuestion: " + question  
    print(ask(model, prompt))
    print("SOURCE:", row[1])
print("MODEL:", model)    