import json

import httpx
import pytest
from pydantic import ValidationError

from triage.__main__ import parse_args
from triage.client import fetch_post
from triage.loading import load_category_keywords, load_tickets
from triage.models import Ticket
from triage.report import build_report
from triage.rules import classify, detect_category


def make_ticket(title: str, description: str) -> Ticket:
    return Ticket(id=99, title=title, description=description)


def test_load_category_keywords():
    keywords = load_category_keywords()
    assert isinstance(keywords, dict)
    assert "access" in keywords
    assert "network" in keywords


def test_urgent_ticket_is_p1():
    ticket = make_ticket("VPN not connecting", "Server unreachable, urgent")
    assert classify(ticket) == "P1 - Urgent"


def test_password_ticket_is_access_request():
    ticket = make_ticket("Forgot password", "Need a password reset")
    assert classify(ticket) == "P3 - Access request"


def test_normal_ticket_is_p2():
    ticket = make_ticket("Report page error", "Application shows an error")
    assert classify(ticket) == "P2 - Normal"


def test_billing_category():
    ticket = make_ticket("Invoice is wrong", "Billing payment duplicated")
    assert detect_category(ticket) == "billing"


def test_hardware_category():
    ticket = make_ticket("Keyboard not working", "Laptop keyboard keys are stuck")
    assert detect_category(ticket) == "hardware"


def test_unknown_ticket_falls_back_to_general():
    ticket = make_ticket("Office chair", "Chair wheel is loose")
    assert detect_category(ticket) == "general"


def test_access_wins_over_network():
    ticket = make_ticket("Password reset", "Password reset for wifi")
    assert detect_category(ticket) == "access"


def test_load_tickets_reads_json():
    tickets, errors = load_tickets()
    assert isinstance(tickets[0], Ticket)
    assert errors == []


def test_uppercase_urgent_still_p1():
    ticket = make_ticket("Server Down", "The server is down")
    assert classify(ticket) == "P1 - Urgent"


def test_empty_description_uses_title():
    ticket = make_ticket("Forgot password", "")
    assert classify(ticket) == "P3 - Access request"
    assert detect_category(ticket) == "access"


def test_empty_title_is_rejected():
    with pytest.raises(ValidationError):
        Ticket(id=1, title="", description="Missing title")


def test_category_keywork_inside_another_word():
    ticket = make_ticket("Networking event", "Team lunch planning")
    assert detect_category(ticket) == "general"


def test_keyword_with_punctuation_matches():
    ticket = make_ticket("VPN!!!", "It is down again")
    assert detect_category(ticket) == "network"


def test_stolen_keyword_is_urgent():
    ticket = make_ticket("stolen machine", "machine stolen from yard")
    assert classify(ticket) == "P1 - Urgent"
    assert detect_category(ticket) == "general"


def test_model_ticket_rejects_negative_id():
    with pytest.raises(ValidationError):
        Ticket(id=-1, title="Negative ID", description="This should fail")


def test_model_ticket_rejects_empty_title():
    with pytest.raises(ValidationError):
        Ticket(id=1, title="", description="This should fail")


def test_model_ticket_accepts_empty_description():
    ticket = Ticket(id=1, title="Valid Title", description="")
    assert ticket.description == ""


def test_model_ticket_rejects_extra_fields():
    with pytest.raises(ValidationError):
        Ticket(id=1, title="Valid Title", description="", extra_field="not allowed")


def test_model_id_field_rejects_non_integer():
    with pytest.raises(ValidationError):
        Ticket(id="5", title="Valid Title", description="")


def test_load_tickets_missing_file(tmp_path):
    missing_file = tmp_path / "nope.json"
    with pytest.raises(FileNotFoundError):
        load_tickets(str(missing_file))


def test_load_tickets_invalid_json(tmp_path):
    invalid_json_file = tmp_path / "invalid.json"
    invalid_json_file.write_text("{invalid json}")
    with pytest.raises(ValueError):
        load_tickets(str(invalid_json_file))


def test_load_tickets_valid_and_invalid(tmp_path):
    mixed_file = tmp_path / "mixed.json"
    mixed_file.write_text(
        json.dumps(
            [
                {"id": 1, "title": "Valid", "description": "Valid ticket"},
                {"id": 2, "title": "", "description": "Missing title"},
            ]
        )
    )
    tickets, errors = load_tickets(str(mixed_file))
    assert len(tickets) == 1
    assert len(errors) == 1
    assert tickets[0].title == "Valid"
    assert (
        "index 1" in errors[0]
    )  # The error message should indicate the index of the invalid ticket


def test_parse_args_defaults():
    args = parse_args([])
    assert args.input == "tickets.json"
    assert args.output is None
    assert args.verbose is False


def test_parse_args_custom():
    args = parse_args(["--input", "in.json", "--output", "out.json", "--verbose"])
    assert args.input == "in.json"
    assert args.output == "out.json"
    assert args.verbose is True


def test_build_report_shape():
    report = build_report([make_ticket("VPN down", "Server unreachable, urgent")])
    assert report == [
        {
            "id": 99,
            "title": "VPN down",
            "priority": "P1 - Urgent",
            "category": "network",
        }
    ]


def test_fetch_post_parses_json():
    def handler(request):
        return httpx.Response(200, json={"id": 1, "title": "Hello"})

    transport = httpx.MockTransport(handler)
    assert fetch_post(1, transport=transport) == {"id": 1, "title": "Hello"}

def test_fetch_post_raises_on_404():
    transport = httpx.MockTransport(lambda request: httpx.Response(404))
    with pytest.raises(httpx.HTTPStatusError):
        fetch_post(99999, transport=transport)
