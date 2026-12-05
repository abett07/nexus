import sqlite3

from registry import list_models, pick
from verify import verify
from cache import get_cached, put_cached, load_cache, save_cache


def search(keyword):
    db = sqlite3.connect("nexus.db")
    return db.execute("SELECT text, sha FROM docs WHERE docs MATCH ?", (keyword,)).fetchone()


def check(name, ok):
    print(("PASS" if ok else "FAIL"), "-", name)
    assert ok, name


check("registry lists both models", list_models() == ["bonsai-2:4b", "bonsai-2:9b"])
check("registry default is 4b", pick() == "bonsai-2:4b")
check("registry pick 9b", pick("bonsai-2:9b") == "bonsai-2:9b")
check("registry unknown is None", pick("nope") is None)

ok, score, missing = verify("frobnicate mode turns the widget on.", "frobnicate mode turns the widget on.")
check("verifier passes good answer", ok and score == 1.0)
ok, score, missing = verify("I don't know anything about WidgetLib.", "frobnicate mode turns the widget on.")
check("verifier fails bad answer", not ok)

put_cached("Test question?", "Test answer.", "abc123", "bonsai-2:4b")
check("cache stores and returns", get_cached("Test question?")["answer"] == "Test answer.")
check("cache key ignores case", get_cached("TEST QUESTION?")["source"] == "abc123")
cache = load_cache()
cache.pop("test question?", None)
save_cache(cache)

check("notebook finds frobnicate", search("frobnicate")[1] == "b87ea3438676")
check("notebook finds bonsai", search("bonsai")[1] == "9026359d4da6")

print("ALL TESTS PASSED")