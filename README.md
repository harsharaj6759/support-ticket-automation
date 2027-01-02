# Support Ticket Automation

A Python command-line tool that triages support tickets automatically: it reads tickets from JSON, validates them, and assigns each one a priority (P1/P2/P3) and a category (network, access, billing, hardware, software, general) using configurable keyword rules.

## Why I built this

Coming from a support background, I wanted to automate the first step of ticket handling — classification — and learn production Python by building something real. This is the foundation of a longer AI automation project; later phases add an API, LLM summaries, and RAG over support documentation, deployed on Azure.

## How it works

- `tickets.json` — input tickets (synthetic data)
- `category_keywords.json` and `urgent_keywords.json` — classification rules, editable without code changes
- `triage/` — the Python package: ticket model and validation, classification rules, JSON loading, and the command-line entry point
- Invalid ticket records are reported and skipped, so one bad record does not stop the rest of the batch from being triaged
- `tests/` — pytest suite covering priorities, categories, validation, and edge cases

## Run it

```bash
pip install -r requirements.txt
python -m triage
```

Useful options:

```bash
python -m triage --help
python -m triage --input tickets.json
python -m triage --verbose
```

## Run the tests

```bash
python -m pytest -v
```

## What I learned

- Python functions, dataclasses, type hints, and list comprehensions
- Reading JSON and separating config from code
- Structuring code as a package with modules and a `__main__` entry point
- Validating input with Pydantic, and designing for partial failure: skip the invalid record, process the rest
- Error handling and logging instead of print debugging
- Building a CLI with argparse
- Writing pytest tests, then fixing edge cases (capitalisation, empty fields, keyword substring traps)
