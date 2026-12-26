import pytest
from pydantic import ValidationError

from applications.reimbursement.models import RelevanceAssessment


def valid_assessment_fields() -> dict:
    """A synthetic model response citing a development goal. Tests override one field."""
    return {
        "relevance": "relevant",
        "evidence_refs": ["GOAL-1"],
        "rationale": "The course supports the documented goal to build data engineering skills.",
    }


@pytest.mark.parametrize(
    "decision_field, value",
    [
        ("approved_amount_cents", 90000),
        ("amount_cents", 90000),
        ("approval_state", "approved"),
        ("recommendation", "eligible"),
    ],
)
def test_assessment_rejects_decision_fields(decision_field, value):
    # The model judges relevance only. Amount, recommendation and approval belong to code.
    with pytest.raises(ValidationError) as excinfo:
        RelevanceAssessment(**valid_assessment_fields(), **{decision_field: value})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "extra_forbidden"
    assert errors[0]["loc"] == (decision_field,)


@pytest.mark.parametrize("relevance", ["relevant", "not_relevant", "uncertain"])
def test_assessment_accepts_allowed_relevance_values(relevance):
    assessment = RelevanceAssessment(**{**valid_assessment_fields(), "relevance": relevance})

    assert assessment.relevance == relevance


@pytest.mark.parametrize("bad_relevance", ["definitely", "", "Relevant"])
def test_assessment_rejects_unknown_relevance_value(bad_relevance):
    with pytest.raises(ValidationError) as excinfo:
        RelevanceAssessment(**{**valid_assessment_fields(), "relevance": bad_relevance})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "literal_error"
    assert errors[0]["loc"] == ("relevance",)
