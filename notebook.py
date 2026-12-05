import hashlib 
import sqlite3

db = sqlite3.connect("nexus.db")
db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS docs USING fts5(scope UNINDEXED, name UNINDEXED, version UNINDEXED, text, sha UNINDEXED)")

text = "WidgetLib v2: frobnicate mode turns the widget on. Use widget.frobnocate() to start it."

sha = hashlib.sha256(text.encode()).hexdigest()[:12]
db.execute("DELETE FROM docs WHERE sha = ?" , (sha,))
db.execute("INSERT INTO docs VALUES (?, ?, ?, ?, ?)",("demo", "WidgetLib","2",text,sha))
db.commit()

row = db.execute("SELECT text,sha FROM docs WHERE docs MATCH 'frobnicate'").fetchone()
print("FOUNDD:", row[0])
print("FINGERPRINT:",row[1])
