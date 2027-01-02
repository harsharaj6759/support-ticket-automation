import json
import logging
from pathlib import Path

from pydantic import ValidationError

from triage.models import Ticket

logger = logging.getLogger(__name__)


def load_urgent_keywords(path: str = "urgent_keywords.json") -> list[str]:
    with open(path) as file:
        data = json.load(file)
    return data


def load_tickets(path: str = "tickets.json") -> tuple[list[Ticket], list[str]]:
    file_path = Path(path)
    if not (file_path.exists()):
        raise FileNotFoundError(f"File not found: {path}")

    try:
        data = json.loads(file_path.read_text())
    except json.JSONDecodeError as error:
        raise ValueError(f"{path} is not a valid json: {error}") from error

    tickets = []
    errors = []
    for index, item in enumerate(data):
        try:
            tickets.append(Ticket.model_validate(item))
        except ValidationError as error:
            errors.append(f"Error in ticket at index {index} at {path}: {error}")
    return tickets, errors


def load_category_keywords(
    path: str = "category_keywords.json",
) -> dict[str, list[str]]:
    with open(path) as file:
        data = json.load(file)
    return {category: keywords for category, keywords in data.items()}
