import logging
import sys
import argparse

from triage.loading import load_tickets
from triage.rules import classify, detect_category
from triage.report import build_report, write_report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Triage support tickets from a JSON file."
    )
    parser.add_argument(
        "--input", default="tickets.json", help="Input tickets JSON file"
    )
    parser.add_argument(
        "--output", help="Write the report to this JSON file instead of printing"
    )
    parser.add_argument("--verbose", action="store_true", help="Show debug logging")
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    logger = logging.getLogger(__name__)

    try:
        tickets, errors = load_tickets(args.input)
    except (FileNotFoundError, ValueError) as error:
        logger.error("%s", error)
        sys.exit(1)

    for error in errors:
        logger.warning("%s", error)
    logger.info("Loaded %d tickets, rejected %d", len(tickets), len(errors))

    report = build_report(tickets)
    if args.output:
        write_report(report, args.output)
        logger.info("Report written to %s", args.output)
    else:
        for row in report:
            print(row["id"], row["priority"], row["category"])


if __name__ == "__main__":
    main()
