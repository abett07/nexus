import sqlite3

def search(question):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?", (question,)).fetchone()

def model_a(question):
    row = search(question)
    if row is None:
        return "I Don't Know.", None
    return "Frobnicate mode turns the widget on." , row[1]

def model_b(question):
    row = search(question)
    if row is None:
        return "I Don't Know.", None
    return "The Notebook says: use widget.frobnicate() to start it.", row[1] 

answer_a, sha_a = model_a("frobnicate")
answer_b, sha_b = model_b("frobnicate")
print("Model A:" , answer_a, "| source:", sha_a)
print("Model B:" , answer_b, "| source:", sha_b)
print("SAME SOURCE:", sha_a == sha_b)        