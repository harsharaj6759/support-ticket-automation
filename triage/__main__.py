
from triage.loading import load_tickets
from triage.rules import classify, detect_category


def main() -> None:
    tickets = load_tickets()
    for ticket in tickets:
        print(ticket.id, classify(ticket), detect_category(ticket))

if __name__ == "__main__":
    main()