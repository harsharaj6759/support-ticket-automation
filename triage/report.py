import json
from pathlib import Path

from triage.models import Ticket
from triage.rules import classify, detect_category


def build_report(tickets: list[Ticket]) -> list[dict]:
    return [
        {
            "id": ticket.id,
            "title": ticket.title,
            "priority": classify(ticket),
            "category": detect_category(ticket),
        }
        for ticket in tickets
    ]


def write_report(report: list[dict], path: str) -> None:
    Path(path).write_text(json.dumps(report, indent=2))
