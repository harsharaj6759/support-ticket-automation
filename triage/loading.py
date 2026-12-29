import json
from triage.models import Ticket

def load_urgent_keywords(path: str = "urgent_keywords.json") -> list[str]:
    with open(path) as file:
        data = json.load(file)
    return data 

def load_tickets(path: str = "tickets.json") -> list[Ticket]:
    with open(path) as file:
        data = json.load(file)
    return [Ticket.model_validate(ticket) for ticket in data]

def load_category_keywords(path: str = "category_keywords.json")  -> dict[str, list[str]]:
    with open(path) as file:
        data = json.load(file)
    return {category: keywords for category, keywords in data.items()}
