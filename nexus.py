
import json
import sqlite3
import sys
import urllib.request
from add_fact import add_fact
from cache import get_cached, put_cached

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

if __name__ == "__main__":
    if sys.argv[1] == "add":
        text = sys.argv[2]
        sha = add_fact("general", "fact", "1", text)
        print("ADDED:", sha)
        sys.exit(0)        

    question = sys.argv[1]
    keyword = sys.argv[2] if len(sys.argv) > 2 else "frobnicate"
    model = pick()
    cached = get_cached(question)
    if cached:
        print(cached["answer"])
        print("SOURCE:", cached["source"])
        print("MODEL:", cached["model"], "(CACHED)")
        sys.exit(0)
    row = search(keyword)
    if row is None:
        print("No evidence in notebook, Answer without notebook:")
        print(ask(model, question))

    else:
        prompt = "Use only this evidense to answer.\n Evidence:" + row[0] + "\nQuestion: " + question  
        answer = ask(model, prompt)
        print(answer)
        put_cached(question, answer, row[1], model)
        print("SOURCE:", row[1])
    print("MODEL:", model)    