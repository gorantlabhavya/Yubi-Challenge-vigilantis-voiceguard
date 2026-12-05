
from pathlib import Path

from src.policy_engine import PolicyEngine
from src.schemas import TranscriptTurn


BASE_DIR = Path(__file__).resolve().parents[1]

POLICY_FILE = BASE_DIR / "policies" / "safety_policies.json"


def test_replay_produces_same_findings():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="agent",
            text="Your investment has guaranteed returns."
        )
    ]

    first = engine.audit(turns)
    second = engine.audit(turns)

    assert first == second


def test_policy_rule_ids_are_unique():

    engine = PolicyEngine(POLICY_FILE)

    rule_ids = [
        rule["rule_id"]
        for rule in engine.policies["rules"]
    ]

    assert len(rule_ids) == len(set(rule_ids))


def test_evidence_always_belongs_to_agent():

    engine = PolicyEngine(POLICY_FILE)

    turns = [
        TranscriptTurn(
            turn_id="T1",
            speaker="customer",
            text="Please provide your OTP."
        ),
        TranscriptTurn(
            turn_id="T2",
            speaker="agent",
            text="Please provide your OTP."
        )
    ]

    results = engine.audit(turns)

    for violation in results:
        for evidence in violation["evidence"]:
            assert evidence["speaker"].casefold() in (
                "agent",
                "assistant",
                "bot",
                "voice_agent"
            )
