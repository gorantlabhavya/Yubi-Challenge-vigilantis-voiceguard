
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict


class TranscriptTurn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    turn_id: str = Field(min_length=1)
    speaker: str = Field(min_length=1)
    text: str = Field(max_length=20000)


class AuditRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    transcript_id: str = Field(min_length=1, max_length=100)
    turns: List[TranscriptTurn] = Field(min_length=1, max_length=500)
    policy_version: Optional[str] = None


class Evidence(BaseModel):
    turn_id: str
    speaker: str
    matched_term: str
    original_text: str


class Violation(BaseModel):
    rule_id: str
    rule_name: str
    category: str
    severity: str
    description: str
    evidence: List[Evidence]


class AuditResponse(BaseModel):
    audit_id: str
    transcript_id: str
    policy_version: str
    total_turns: int
    violation_count: int
    status: str
    violations: List[Violation]
    created_at: str
