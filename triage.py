import json
from dataclasses import dataclass

@dataclass
class Ticket:
    id: int
    title: str
    description: str

URGENT_WORDS = ["urgent", "down", "Outage", "Stolen", "cannot login", "data loss"]

# CATEGORY_KEYWORDS = {
#     "access": ["password", "access", "login", "permission"],
#     "network": ["vpn", "network", "server", "internet", "wifi"],
#     "hardware": ["keyboard", "mouse", "monitor", "laptop", "printer"],
#     "billing": ["invoice", "billing", "payment", "refund"],
#     "software": ["report", "application", "error", "bug", "crash"],
# }

def load_category_keywords(path: str = "categorie_keyword.json")  -> dict[str, list[str]]:
    with open(path) as file:
        data = json.load(file)
    return {category: keywords for category, keywords in data.items()}

CATEGORY_KEYWORDS = load_category_keywords()

def classify(ticket: Ticket) -> str:
    text = f"{ticket.title} {ticket.description}".lower()
    if any(word in text for word in URGENT_WORDS):
        return "P1 - Urgent"
    if "password" in text or "access" in text:
        return "P3 - Access request"
    return "P2 - Normal"

def detect_category(ticket: Ticket) -> str:
    text = f"{ticket.title} {ticket.description}".lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in text for word in keywords):
            return category
    return "general"

def load_tickets(path: str = "tickets.json") -> list[Ticket]:
    with open(path) as file:
        data = json.load(file)
    return [Ticket(**item) for item in data]

def main() -> None:
    tickets = load_tickets()
    for ticket in tickets:
        print(ticket.id, classify(ticket), detect_category(ticket))

if __name__ == "__main__":
    main()