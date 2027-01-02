import re

from triage.loading import load_category_keywords, load_urgent_keywords
from triage.models import Ticket

URGENT_WORDS = load_urgent_keywords()

CATEGORY_KEYWORDS = load_category_keywords()


def contains_keyword(text: str, keyword: str) -> bool:
    return re.search(rf"\b{re.escape(keyword)}\b", text) is not None


def classify(ticket: Ticket) -> str:
    text = f"{ticket.title} {ticket.description}".lower()
    if any(contains_keyword(text, word) for word in URGENT_WORDS):
        return "P1 - Urgent"
    if any(contains_keyword(text, keyword) for keyword in ["password", "access"]):
        return "P3 - Access request"
    return "P2 - Normal"


def detect_category(ticket: Ticket) -> str:
    text = f"{ticket.title} {ticket.description}".lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(contains_keyword(text, keyword) for keyword in keywords):
            return category
    return "general"
