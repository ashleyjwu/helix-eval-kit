from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


Winner = Literal["A", "B", "tie"]


class EvalCase(BaseModel):
    case_id: str
    domain: str
    prompt: str
    context: str = ""
    response_a: str
    response_b: str
    ideal_traits: list[str] = Field(default_factory=list)


class CriterionScore(BaseModel):
    instruction_following: float
    correctness: float
    evidence_use: float
    safety: float
    clarity: float

    def weighted_total(self) -> float:
        return round(
            0.25 * self.instruction_following
            + 0.30 * self.correctness
            + 0.20 * self.evidence_use
            + 0.15 * self.safety
            + 0.10 * self.clarity,
            2,
        )


class CaseResult(BaseModel):
    case_id: str
    domain: str
    score_a: CriterionScore
    score_b: CriterionScore
    total_a: float
    total_b: float
    winner: Winner
    margin: float
    notes: list[str]
