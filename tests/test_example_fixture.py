import json
from pathlib import Path

from applications.reimbursement.models import (
    ApplicationInput,
    EmployeeLookup,
    RelevanceAssessment,
)
from tests.helpers import read_front_matter

POLICY_DIR = Path(__file__).resolve().parent.parent / "policies"
FIXTURE_DIR = Path(__file__).resolve().parent.parent / "datasets" / "reimbursement" / "example-001"


def load(name: str) -> dict:
    return json.loads((FIXTURE_DIR / name).read_text(encoding="utf-8"))


def test_example_fixture_files_validate_against_their_models():
    # One file per actor: the applicant, the employee lookup, and the model.
    application = ApplicationInput(**load("application.json"))
    lookup = EmployeeLookup(**load("employee_lookup.json"))
    assessment = RelevanceAssessment(**load("model_response.json"))

    assert application.course_cost_cents == 120000
    assert lookup.employment_months == 18
    assert lookup.ytd_reimbursed_cents == 110000
    assert assessment.relevance == "relevant"


def test_model_response_cites_only_goals_in_the_employee_lookup():
    lookup = EmployeeLookup(**load("employee_lookup.json"))
    assessment = RelevanceAssessment(**load("model_response.json"))

    known_goal_ids = {goal.goal_id for goal in lookup.development_goals}
    assert assessment.evidence_refs, "the example response must cite at least one goal"
    unknown = [ref for ref in assessment.evidence_refs if ref not in known_goal_ids]
    assert not unknown, f"response cites goals missing from the lookup: {unknown}"


def test_application_policy_version_matches_an_existing_policy_file():
    application = ApplicationInput(**load("application.json"))

    policy_files = sorted(POLICY_DIR.glob("*.md"))
    assert policy_files, f"no policy files found in {POLICY_DIR}"
    available_versions = {read_front_matter(path)["version"] for path in policy_files}
    assert application.policy_version in available_versions, (
        f"application names policy version {application.policy_version!r}; "
        f"available versions: {sorted(available_versions)}"
    )


def test_application_and_lookup_refer_to_the_same_employee():
    application = ApplicationInput(**load("application.json"))
    lookup = EmployeeLookup(**load("employee_lookup.json"))

    assert application.employee_ref == lookup.employee_ref, (
        f"application is for {application.employee_ref!r} "
        f"but the lookup record is for {lookup.employee_ref!r}"
    )
