# NEXUS

**Models are replaceable. Knowledge persists.**

NEXUS is a local-first AI runtime. It picks a suitable local model, retrieves version-correct knowledge from its notebook, and verifies results — all on your own machine, under a small GPU.

## What it proves

- **Swap:** two different real models answer from the same notebook fact and cite the same fingerprint.
- **Baseline:** without the notebook, models honestly say "I don't know"; with it, both answer correctly.
- **Retrieval:** each question finds its own fact — different questions, different fingerprints.

## Quickstart

Requirements: Python 3.11+, Ollama, a Bonsai model.

```bash
git clone https://github.com/abett07/nexus.git
cd nexus
python3 -m venv .venv
source .venv/bin/activate
ollama pull bonsai-2:4b
python3 notebook.py
python3 nexus.py "What is frobnicate mode in WidgetLib v2?"


## Usage 
Ask a question (default model + notebook evidence):

bash
python3 nexus.py "What is frobnicate mode in WidgetLib v2?"
python3 nexus.py "What is Bonsai 2 4B?" bonsai
Add a fact:

bash
python3 nexus.py add "The NEXUS notebook stores facts in SQLite with FTS5 search."
Run the API server:

bash
python3 server.py
curl "http://127.0.0.1:8765/ask?q=What+is+frobnicate+mode"
Other tools:

bash
python3 baseline.py    # notebook vs no-notebook comparison
python3 swap_real.py   # two real models, same source
python3 dream.py       # review the notebook
python3 test_nexus.py  # all checks, no model needed
How it works
Notebook (notebook.py, nexus.db) — facts live in SQLite with FTS5 search. Every fact has a SHA fingerprint.
Registry (models.json, registry.py) — the models this machine has, and which one is default.
CLI (nexus.py) — pick a model, search the notebook, ask with evidence, print answer + SOURCE + MODEL.
Cache (cache.py) — repeat questions return instantly.
Verifier (verify.py) — checks an answer against its evidence.
API (server.py) — GET /ask returns JSON for other programs.
Project status
M1 core proof complete. M2 MVP complete (CLI, API, cache, verifier, tests, dreaming review).