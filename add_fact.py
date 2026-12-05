import hashlib
import sqlite3

def add_fact(scope, name , version , text):
    db = sqlite3.connect("nexus.db")
    sha = hashlib.sha256(text.encode()).hexdigest()[:12]
    row = db.execute("SELECT sha FROM docs WHERE sha = ?", (sha,)).fetchone()
    if row:
        print("ALREADY THERE:", sha)
        return sha
    db.execute("INSERT INTO docs(scope, name , version , text, sha) VALUES (?,?,?,?,?)",(scope, name,version,text,sha))
    db.commit()
    print("ADDED:", sha)
    return sha


if __name__ == "__main__":
    add_fact("models", "Bonsai 2 4B", "2",
             "Bonsai 2 4B is a ternary rebuild of Qwen3.5-4B. It runs on stock Ollama with ollama run bonsai-2:4b.")