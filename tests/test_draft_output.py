import pytest
from pydantic import ValidationError

from applications.reimbursement.models import DraftOutput


def valid_draft_fields() -> dict:
    """A synthetic draft for the example case: eligible, 90000 cents, pending approval."""
    return {
        "application_id": "APP-001",
        "recommendation": "eligible",
        "amount_cents": 90000,
        "policy_clause_ids": ["P-01", "P-02", "P-03", "P-04"],
        "relevance": {
            "relevance": "relevant",
            "evidence_refs": ["GOAL-1"],
            "rationale": "The course supports the documented goal.",
        },
        "validation_findings": [],
        "approval_state": "pending",
    }


@pytest.mark.parametrize("bad_state", ["approved", "rejected", "paid", "Pending", ""])
def test_draft_only_allows_pending_approval_state(bad_state):
    # P-06: a human approves final decisions. A draft can never carry any other state.
    with pytest.raises(ValidationError) as excinfo:
        DraftOutput(**{**valid_draft_fields(), "approval_state": bad_state})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "literal_error"
    assert errors[0]["loc"] == ("approval_state",)


@pytest.mark.parametrize("recommendation", ["eligible", "ineligible", "needs_review"])
def test_draft_accepts_allowed_recommendations(recommendation):
    # needs_review carries no payable amount, so amount_cents is None for that case.
    amount = 90000 if recommendation == "eligible" else None
    draft = DraftOutput(
        **{**valid_draft_fields(), "recommendation": recommendation, "amount_cents": amount}
    )

    assert draft.recommendation == recommendation


@pytest.mark.parametrize("bad_recommendation", ["approved-ish", "approved", "", "Eligible"])
def test_draft_rejects_unknown_recommendation(bad_recommendation):
    with pytest.raises(ValidationError) as excinfo:
        DraftOutput(**{**valid_draft_fields(), "recommendation": bad_recommendation})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "literal_error"
    assert errors[0]["loc"] == ("recommendation",)


def test_draft_rejects_negative_amount():
    with pytest.raises(ValidationError) as excinfo:
        DraftOutput(**{**valid_draft_fields(), "amount_cents": -500})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "greater_than_equal"
    assert errors[0]["loc"] == ("amount_cents",)


@pytest.mark.parametrize("float_amount", [90000.5, 90000.0])
def test_draft_rejects_float_amount(float_amount):
    with pytest.raises(ValidationError) as excinfo:
        DraftOutput(**{**valid_draft_fields(), "amount_cents": float_amount})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "int_type"
    assert errors[0]["loc"] == ("amount_cents",)


def test_draft_accepts_zero_amount():
    draft = DraftOutput(**{**valid_draft_fields(), "amount_cents": 0})

    assert draft.amount_cents == 0


@pytest.mark.parametrize("amount", [90000, 0])
def test_needs_review_draft_must_not_carry_an_amount(amount):
    # No evidence-backed amount exists for a draft that needs review. Even 0 would read as a figure.
    with pytest.raises(ValidationError) as excinfo:
        DraftOutput(
            **{**valid_draft_fields(), "recommendation": "needs_review", "amount_cents": amount}
        )

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "value_error"
    assert errors[0]["loc"] == ()  # a whole-model rule, not tied to one field
    assert "needs_review" in errors[0]["msg"]
