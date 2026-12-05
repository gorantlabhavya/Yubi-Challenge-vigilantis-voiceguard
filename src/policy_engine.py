
import json
import re
from pathlib import Path

from src.normalizer import normalize_text


class PolicyEngine:

    ALLOWED_SEVERITIES = {"low", "medium", "high", "critical"}

    AGENT_SPEAKERS = {
        "agent",
        "assistant",
        "bot",
        "voice_agent"
    }

    def __init__(self, policy_file):
        self.policy_file = Path(policy_file)
        self.policies = self._load_policies()

    def _load_policies(self):
        with self.policy_file.open(
            "r",
            encoding="utf-8"
        ) as file:
            policies = json.load(file)

        if not isinstance(policies, dict):
            raise ValueError("Policy configuration must be an object.")

        rules = policies.get("rules")

        if not isinstance(rules, list):
            raise ValueError("Policies must contain a rules list.")

        seen_ids = set()

        for rule in rules:
            required = {
                "rule_id",
                "name",
                "category",
                "severity",
                "description",
                "enabled",
                "match_type",
                "terms"
            }

            if not required.issubset(rule):
                raise ValueError("A policy rule is missing required fields.")

            rule_id = rule["rule_id"]

            if not isinstance(rule_id, str) or not rule_id:
                raise ValueError("Invalid policy rule ID.")

            if rule_id in seen_ids:
                raise ValueError(f"Duplicate rule ID: {rule_id}")

            seen_ids.add(rule_id)

            if rule["severity"] not in self.ALLOWED_SEVERITIES:
                raise ValueError(f"Invalid severity in {rule_id}")

            if not isinstance(rule["enabled"], bool):
                raise ValueError(f"Invalid enabled value in {rule_id}")

            if rule["match_type"] != "phrase_any":
                raise ValueError(f"Unsupported match type in {rule_id}")

            if not isinstance(rule["terms"], list):
                raise ValueError(f"Invalid terms in {rule_id}")

            if not all(
                isinstance(term, str) and term.strip()
                for term in rule["terms"]
            ):
                raise ValueError(f"Empty or invalid term in {rule_id}")

        return policies

    @property
    def version(self):
        return self.policies["policy_version"]

    def audit(self, turns):
        violations = []

        for rule in self.policies["rules"]:

            if not rule["enabled"]:
                continue

            for turn in turns:

                speaker = turn.speaker.casefold()

                # Only inspect agent-generated responses.
                if speaker not in self.AGENT_SPEAKERS:
                    continue

                normalized = normalize_text(turn.text)
                evidence = []

                for term in rule["terms"]:
                    normalized_term = normalize_text(term)

                    pattern = (
                        r"(?<!\w)"
                        + re.escape(normalized_term)
                        + r"(?!\w)"
                    )

                    if re.search(pattern, normalized):
                        evidence.append({
                            "turn_id": turn.turn_id,
                            "speaker": turn.speaker,
                            "matched_term": term,
                            "original_text": turn.text
                        })

                if evidence:
                    violations.append({
                        "rule_id": rule["rule_id"],
                        "rule_name": rule["name"],
                        "category": rule["category"],
                        "severity": rule["severity"],
                        "description": rule["description"],
                        "evidence": evidence
                    })

        return violations
