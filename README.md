# Support Ticket Automation

A Python tool that triages support tickets automatically: it reads
tickets from JSON, assigns a priority (P1/P2/P3) and a category
(network, access, billing, hardware, software, general) using
configurable keyword rules.

## Why I built this
Coming from a support background, I wanted to automate the first
step of ticket handling — classification — and learn production
Python by building something real. This is week 1 of a longer
AI automation project; later phases add an API, LLM summaries,
and RAG over support documentation, deployed on Azure.

## How it works
- `tickets.json` — input tickets (synthetic data)
- `category_keywords.json` — category rules, editable without code changes
- `triage.py` — classification logic (`classify`, `detect_category`)
- `tests/` — pytest suite covering priorities, categories, and edge cases

## Run it
​```
pip install -r requirements.txt
python triage.py
​```

## Run the tests
​```
python -m pytest -v
​```

## What I learned
- Python functions, dataclasses, type hints, and list comprehensions
- Reading JSON and separating config from code
- Writing pytest tests first, then fixing edge cases
  (capitalisation, empty fields, keyword substring traps)