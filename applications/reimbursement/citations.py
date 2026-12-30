from applications.reimbursement.models import EmployeeLookup, RelevanceAssessment


def validate_citations(assessment: RelevanceAssessment, lookup: EmployeeLookup) -> list[str]:
    findings = []
    # P-02: a relevant verdict needs supporting evidence cited.
    if assessment.relevance == "relevant" and not assessment.evidence_refs:
        findings.append("relevant verdict cites no evidence")
    known_goal_ids = {goal.goal_id for goal in lookup.development_goals}
    findings.extend(
        f"unknown citation: {ref}"
        for ref in assessment.evidence_refs
        if ref not in known_goal_ids
    )
    return findings
