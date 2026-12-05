import sqlite3

def review():
    db = sqlite3.connect("nexus.db")
    rows = db.execute("SELECT scope, name, version, text, sha FROM docs").fetchall()
    print("FACTS:", len(rows))
    seen = {}
    for scope, name, version, text, sha in rows:
        if sha in seen:
            print("DUPLICATE:", sha, "-", name, "already seen as", seen[sha])
        else:
            seen[sha] = name
        keyword = name.split()[0].lower()
        found = db.execute("SELECT sha FROM docs WHERE docs MATCH ?", (keyword + "*",)).fetchone()
        status = "OK" if found and found[0] == sha else "NOT FOUND by keyword " + keyword
        print(f"- {name} ({scope} {version}) [{sha}] {status}")
    print("REVIEW DONE")

if __name__ == "__main__":
    review()