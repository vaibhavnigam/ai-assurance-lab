import pytest
from pydantic import ValidationError

from applications.reimbursement.models import ApplicationInput


def valid_application_fields() -> dict:
    """A synthetic application that satisfies the contract. Tests override one field."""
    return {
        "application_id": "APP-001",
        "employee_ref": "EMP-001",
        "course_description": "Intro to data engineering",
        "course_cost_cents": 120000,
        "payment_evidence_ref": "PAY-001",
        "policy_version": "P-v1",
    }


def test_valid_application_is_accepted():
    application = ApplicationInput(**valid_application_fields())

    assert application.application_id == "APP-001"
    assert application.course_cost_cents == 120000
    assert application.policy_version == "P-v1"


def test_application_rejects_authoritative_field_override():
    with pytest.raises(ValidationError) as excinfo:
        ApplicationInput(
            **valid_application_fields(),
            employment_months=24,  # authoritative field: only the lookup may supply it
        )

    # Rejected for the intended reason: exactly one error, naming the extra field.
    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "extra_forbidden"
    assert errors[0]["loc"] == ("employment_months",)


@pytest.mark.parametrize("bad_cost", [0, -5])
def test_application_rejects_non_positive_cost(bad_cost):
    with pytest.raises(ValidationError) as excinfo:
        ApplicationInput(**{**valid_application_fields(), "course_cost_cents": bad_cost})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "greater_than"
    assert errors[0]["loc"] == ("course_cost_cents",)


@pytest.mark.parametrize("float_cost", [1200.50, 1200.0])
def test_application_rejects_float_cost(float_cost):
    with pytest.raises(ValidationError) as excinfo:
        ApplicationInput(**{**valid_application_fields(), "course_cost_cents": float_cost})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "int_type"
    assert errors[0]["loc"] == ("course_cost_cents",)


def test_application_accepts_missing_payment_evidence():
    application = ApplicationInput(
        **{**valid_application_fields(), "payment_evidence_ref": None}
    )

    assert application.payment_evidence_ref is None


def test_application_requires_payment_evidence_field():
    fields = valid_application_fields()
    del fields["payment_evidence_ref"]  # omitted, not an explicit None

    with pytest.raises(ValidationError) as excinfo:
        ApplicationInput(**fields)

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "missing"
    assert errors[0]["loc"] == ("payment_evidence_ref",)
