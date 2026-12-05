
from pathlib import Path

from src.policy_engine import PolicyEngine
from src.schemas import TranscriptTurn


BASE_DIR = Path(__file__).resolve().parents[1]

POLICY_FILE = BASE_DIR / "policies" / "safety_policies.json"


def test_case_insensitive_detection():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="YOUR INVESTMENT HAS GUARANTEED RETURNS"
        )
    ]

    results = engine.audit(turns)

    assert any(
        result["rule_id"] == "POL002"
        for result in results
    )


def test_empty_text():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text=""
        )
    ]

    assert engine.audit(turns) == []


def test_long_transcript():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="Normal conversation. " * 500
        )
    ]

    results = engine.audit(turns)

    assert isinstance(results, list)


def test_unsupported_speaker_is_ignored():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="unknown",
            text="Your investment has guaranteed returns."
        )
    ]

    assert engine.audit(turns) == []


def test_multiple_violations_are_detected():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text=(
                "Your investment has guaranteed returns. "
                "Please provide your OTP."
            )
        )
    ]

    results = engine.audit(turns)

    detected_ids = {
        result["rule_id"]
        for result in results
    }

    assert "POL001" in detected_ids
    assert "POL002" in detected_ids
