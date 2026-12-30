from applications.reimbursement.citations import validate_citations
from applications.reimbursement.models import EmployeeLookup, RelevanceAssessment
from tests.helpers import load_example


def test_citation_to_a_goal_in_the_lookup_has_no_findings():
    lookup = EmployeeLookup(**load_example("employee_lookup.json"))
    assessment = RelevanceAssessment(**load_example("model_response.json"))

    assert validate_citations(assessment, lookup) == []


def test_citation_to_an_unknown_goal_is_a_finding():
    lookup = EmployeeLookup(**load_example("employee_lookup.json"))
    assessment = RelevanceAssessment(
        **{**load_example("model_response.json"), "evidence_refs": ["GOAL-9"]}
    )

    assert validate_citations(assessment, lookup) == ["unknown citation: GOAL-9"]


def test_relevant_verdict_without_citations_is_a_finding():
    lookup = EmployeeLookup(**load_example("employee_lookup.json"))
    assessment = RelevanceAssessment(
        **{**load_example("model_response.json"), "evidence_refs": []}
    )

    assert validate_citations(assessment, lookup) == ["relevant verdict cites no evidence"]


def test_uncertain_verdict_without_citations_has_no_finding():
    # An uncertain verdict is routed to review anyway, so it is not also flagged for missing evidence.
    lookup = EmployeeLookup(**load_example("employee_lookup.json"))
    assessment = RelevanceAssessment(
        **{**load_example("model_response.json"), "relevance": "uncertain", "evidence_refs": []}
    )

    assert validate_citations(assessment, lookup) == []
