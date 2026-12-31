import logging
import sys

from triage.loading import load_tickets
from triage.rules import classify, detect_category

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)

def main() -> None:
    try:
        tickets, errors = load_tickets()
    except (FileNotFoundError, ValueError) as error:
        logger.error("%s", error)
        sys.exit(1)

    for error in errors:
        logger.warning("%s", error)
    logger.info("Loaded %d tickets, rejected %d", len(tickets), len(errors))
    for ticket in tickets:
        print(ticket.id, classify(ticket), detect_category(ticket))

if __name__ == "__main__":
    main()