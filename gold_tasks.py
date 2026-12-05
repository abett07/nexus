from nexus import search, ask
from registry import pick
from verify import verify

TASKS = [
    ("What is frobnicate mode in WidgetLib v2?", "frobnicate", "WidgetLib v2: frobnicate mode turns the widget on. Use widget.frobnicate() to start it."),
    ("What is Bonsai 2 4B?", "bonsai", "Bonsai 2 4B is a ternary rebuild of Qwen3.5-4B. It runs on stock Ollama with ollama run bonsai-2:4b."),
    ("Where does the NEXUS notebook store facts?", "sqlite", "The NEXUS notebook stores facts in SQLite with FTS5 search."),
    ("Where does NEXUS store cached answers?", "cache", "The NEXUS cache stores answers in cache.json keyed by the lowercase question."),
    ("Which model is the NEXUS default?", "registry", "The NEXUS registry lists bonsai-2:4b as the default model and bonsai-2:9b as the larger model."),
]


def run():
    model = pick()
    results = []
    for question, keyword, evidence in TASKS:
        no = ask(model, question)
        ok_no, score_no, _ = verify(no, evidence)
        row = search(keyword)
        if row is None:
            ok_with, score_with = False, 0.0
        else:
            prompt = "Use only this evidence to answer.\nEvidence: " + row[0] + "\nQuestion: " + question
            with_ans = ask(model, prompt)
            ok_with, score_with, _ = verify(with_ans, evidence)
        print(question)
        print("  WITHOUT:", ok_no, f"({score_no:.2f})")
        print("  WITH:", ok_with, f"({score_with:.2f})")
        results.append((ok_no, ok_with))
    n_no = sum(1 for a, _ in results if a)
    n_with = sum(1 for _, b in results if b)
    print(f"WITHOUT NOTEBOOK: {n_no}/{len(TASKS)}")
    print(f"WITH NOTEBOOK: {n_with}/{len(TASKS)}")


if __name__ == "__main__":
    run()