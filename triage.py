from dataclasses import dataclass

@dataclass
class Ticket:
    id: int
    title: str
    description: str

URGENT_WORDS = ["urgent", "down", "Outage", "Stolen", "cannot login", "data loss"]

def classify(ticket: Ticket) -> str:
    text = f"{ticket.title} {ticket.description}".lower()
    print(text)
    if any(word in text for word in URGENT_WORDS):
        return "P1 - Urgent"
    if "password" in text or "access" in text:
        return "P3 - Access request"
    return "P2 - Normal"

tickets = [
    Ticket(1, "Server down", "Production server is down since 9am"),
    Ticket(2, "Password reset", "Forgot my password, need access"),
    Ticket(3, "Slow report", "Monthly report takes 10 minutes")
]

for ticket in tickets:
    print(ticket.id, classify(ticket))