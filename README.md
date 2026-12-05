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