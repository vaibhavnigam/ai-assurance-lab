from datetime import timedelta

import pytest
from pydantic import ValidationError

from applications.reimbursement.models import DevelopmentGoal, EmployeeLookup


def valid_lookup_fields() -> dict:
    """A synthetic authoritative employee record. Tests override one field."""
    return {
        "employee_ref": "EMP-001",
        "current_role": "Data analyst",
        "development_goals": [
            {"goal_id": "GOAL-1", "description": "Build data engineering skills"},
        ],
        "employment_months": 18,
        "ytd_reimbursed_cents": 110000,
        "record_version": "EMP-REC-v1",
        "as_of_time": "2026-12-01T09:00:00Z",
    }


def test_valid_employee_lookup_is_accepted():
    lookup = EmployeeLookup(**valid_lookup_fields())

    assert lookup.employment_months == 18
    assert lookup.ytd_reimbursed_cents == 110000
    assert lookup.development_goals == [
        DevelopmentGoal(goal_id="GOAL-1", description="Build data engineering skills")
    ]
    # as_of_time is parsed into a timezone-aware UTC datetime, so its age is unambiguous.
    assert lookup.as_of_time.utcoffset() == timedelta(0)


@pytest.mark.parametrize("no_timezone", ["2026-12-01T09:00:00", "2026-12-01"])
def test_lookup_rejects_timestamp_without_timezone(no_timezone):
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**{**valid_lookup_fields(), "as_of_time": no_timezone})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "timezone_aware"
    assert errors[0]["loc"] == ("as_of_time",)


def test_lookup_rejects_negative_ytd_reimbursement():
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**{**valid_lookup_fields(), "ytd_reimbursed_cents": -1})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "greater_than_equal"
    assert errors[0]["loc"] == ("ytd_reimbursed_cents",)


def test_lookup_accepts_zero_ytd_reimbursement():
    lookup = EmployeeLookup(**{**valid_lookup_fields(), "ytd_reimbursed_cents": 0})

    assert lookup.ytd_reimbursed_cents == 0


@pytest.mark.parametrize("float_cents", [110000.5, 110000.0])
def test_lookup_rejects_float_ytd_reimbursement(float_cents):
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**{**valid_lookup_fields(), "ytd_reimbursed_cents": float_cents})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "int_type"
    assert errors[0]["loc"] == ("ytd_reimbursed_cents",)


def test_lookup_rejects_negative_employment_months():
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**{**valid_lookup_fields(), "employment_months": -1})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "greater_than_equal"
    assert errors[0]["loc"] == ("employment_months",)


def test_lookup_accepts_zero_employment_months():
    # A new hire is valid data. Whether 0 months is eligible is a policy rule (P-01), not a schema rule.
    lookup = EmployeeLookup(**{**valid_lookup_fields(), "employment_months": 0})

    assert lookup.employment_months == 0


@pytest.mark.parametrize("float_months", [5.9, 6.0])
def test_lookup_rejects_float_employment_months(float_months):
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**{**valid_lookup_fields(), "employment_months": float_months})

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "int_type"
    assert errors[0]["loc"] == ("employment_months",)


def test_lookup_rejects_unknown_field():
    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(
            **valid_lookup_fields(),
            approved_amount_cents=90000,  # a decision field: a lookup must never carry one
        )

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "extra_forbidden"
    assert errors[0]["loc"] == ("approved_amount_cents",)


def test_lookup_rejects_unknown_field_inside_a_development_goal():
    fields = valid_lookup_fields()
    fields["development_goals"] = [
        {"goal_id": "GOAL-1", "description": "Build data engineering skills", "approved": True}
    ]

    with pytest.raises(ValidationError) as excinfo:
        EmployeeLookup(**fields)

    errors = excinfo.value.errors()
    assert len(errors) == 1
    assert errors[0]["type"] == "extra_forbidden"
    assert errors[0]["loc"] == ("development_goals", 0, "approved")
