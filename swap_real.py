import json
import sqlite3
import urllib.request

OLLAMA = "http://127.0.0.1:11434/api/generate"

def search(question):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?", (question,)).fetchone()

def ask_model(model, question):
    row = search("frobnicate")
    if row is None:
        return "I don't know.", None
    evidence_prompt = "Use only this evidence to answer.\nEvidence: " + row[0] + "\nQuestion: " + question
    data = json.dumps({"model": model, "prompt": evidence_prompt, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        answer = json.loads(r.read())["response"]
    return answer, row[1]

question = "What is frobnicate mode in WidgetLib v2?"
answer_4b, sha_4b = ask_model("bonsai-2:4b", question)
answer_9b, sha_9b = ask_model("bonsai-2:9b", question)
print("Bonsai 4B:", answer_4b, "| SOURCE:", sha_4b)
print("Bonsai 9B:", answer_9b, "| SOURCE:", sha_9b)
print("SAME SOURCE:", sha_4b == sha_9b)
