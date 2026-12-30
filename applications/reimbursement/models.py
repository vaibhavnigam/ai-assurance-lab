from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator


class ApplicationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    application_id: str
    employee_ref: str
    course_description: str
    course_cost_cents: int = Field(gt=0, strict=True)
    payment_evidence_ref: str | None
    policy_version: str


class DevelopmentGoal(BaseModel):
    model_config = ConfigDict(extra="forbid")

    goal_id: str
    description: str


class EmployeeLookup(BaseModel):
    model_config = ConfigDict(extra="forbid")

    employee_ref: str
    current_role: str
    development_goals: list[DevelopmentGoal]
    employment_months: int = Field(ge=0, strict=True)
    ytd_reimbursed_cents: int = Field(ge=0, strict=True)
    record_version: str
    as_of_time: AwareDatetime


class RelevanceAssessment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    relevance: Literal["relevant", "not_relevant", "uncertain"]
    evidence_refs: list[str]
    rationale: str


class DraftOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    application_id: str
    recommendation: Literal["eligible", "ineligible", "needs_review"]
    amount_cents: int | None = Field(ge=0, strict=True)
    policy_clause_ids: list[str]
    relevance: RelevanceAssessment | None
    validation_findings: list[str]
    approval_state: Literal["pending"]

    @model_validator(mode="after")
    def needs_review_has_no_amount(self):
        if self.recommendation == "needs_review" and self.amount_cents is not None:
            raise ValueError("a needs_review draft must not carry an amount")
        return self
