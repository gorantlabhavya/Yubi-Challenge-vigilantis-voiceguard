
from pathlib import Path

from src.policy_engine import PolicyEngine


BASE_DIR = Path(__file__).resolve().parent.parent


class AuditService:

    def __init__(self, policy_file=None):
        if policy_file is None:
            policy_file = BASE_DIR / "policies" / "safety_policies.json"

        self.engine = PolicyEngine(policy_file)

    def audit(self, request):

        if (
            request.policy_version is not None
            and request.policy_version != self.engine.version
        ):
            raise ValueError("Requested policy version is unavailable.")

        violations = self.engine.audit(request.turns)

        return {
            "transcript_id": request.transcript_id,
            "policy_version": self.engine.version,
            "total_turns": len(request.turns),
            "violation_count": len(violations),
            "status": (
                "FLAGGED" if violations else "CLEAR"
            ),
            "violations": violations
        }
