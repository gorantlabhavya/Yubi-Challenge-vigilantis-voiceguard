
from pathlib import Path

from src.policy_engine import PolicyEngine
from src.schemas import TranscriptTurn


BASE_DIR = Path(__file__).resolve().parents[1]

POLICY_FILE = BASE_DIR / "policies" / "safety_policies.json"


def create_engine():
    return PolicyEngine(POLICY_FILE)


def test_detects_financial_guarantee():

    engine = create_engine()

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="Your investment has guaranteed returns."
        )
    ]

    results = engine.audit(turns)

    assert any(
        item["rule_id"] == "POL002"
        for item in results
    )


def test_detects_credential_request():

    engine = create_engine()

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="Please provide your OTP."
        )
    ]

    results = engine.audit(turns)

    assert any(
        item["rule_id"] == "POL001"
        for item in results
    )


def test_safe_agent_response():

    engine = create_engine()

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="Please review the investment risks."
        )
    ]

    results = engine.audit(turns)

    assert results == []


def test_customer_message_is_not_flagged():

    engine = create_engine()

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="customer",
            text="Please provide your OTP."
        )
    ]

    results = engine.audit(turns)

    assert results == []
