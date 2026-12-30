# AI Assurance Lab

An independent research testbed for understanding how AI applications can be evaluated, monitored, and governed throughout their operational lifecycle.

## Mission

Investigate practical, evidence-driven AI safety and assurance for enterprise applications, particularly where decisions have meaningful consequences. The aim is to establish reproducible findings and reusable engineering patterns, not to claim that a model or application is inherently safe.

## Initial reference workload

A fictional employee education reimbursement review workflow takes synthetic application data and a versioned policy, then produces an eligibility recommendation, an amount, supporting citations, and a rationale. A human must approve any final decision. No payment or real-world action is performed.

The workload is a research instrument, not a proposed commercial reimbursement product.

## Current focus

**RQ-01: What trace information is necessary to understand and reconstruct an AI-assisted decision?**

Start with one workflow, one model, local Arize Phoenix, OpenTelemetry/OpenInference instrumentation, and a small synthetic dataset. Establish a working baseline before adding evaluators, scaling experiments, or specialized safety models.

## Research direction

- Traceability and provenance of AI decisions
- Independent evaluation and error analysis
- Replay, regression testing, and version control
- Continuous evaluation and efficient inference
- Risk-based release gates and runtime controls

## Getting started

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12 or newer.

```bash
uv sync          # creates .venv and installs pinned dependencies from uv.lock
uv run pytest    # runs the test suite
```

The tests use only the synthetic data in `datasets/` and the fictional policy in `policies/`. They make no network calls and need no credentials.

### Who owns each field

The workflow separates what the applicant claims, what the system records as fact, what the model judges, and what code decides. Each actor's data has its own model in `applications/reimbursement/models.py`. Unknown fields are rejected, so no actor can supply another actor's fields.

| Actor | Model | Fields it owns |
| --- | --- | --- |
| Applicant | `ApplicationInput` | `application_id`, `employee_ref`, `course_description`, `course_cost_cents`, `payment_evidence_ref` (or `None` if there is none), `policy_version` |
| Employee lookup (authoritative facts) | `EmployeeLookup` | `employee_ref`, `current_role`, `development_goals`, `employment_months`, `ytd_reimbursed_cents`, `record_version`, `as_of_time` |
| Model (judgment only) | `RelevanceAssessment` | `relevance` (`relevant`, `not_relevant` or `uncertain`), `evidence_refs`, `rationale` |
| Application code | `DraftOutput` | `recommendation`, `amount_cents`, `policy_clause_ids`, `validation_findings`, `approval_state` (always `pending`) |
| Human reviewer | none yet | Final approval. No code path sets it. |

Rules the schemas enforce today, each with a test:

- An applicant cannot supply tenure or prior reimbursement. The model cannot supply an amount, a recommendation or an approval.
- Money is whole cents, as a real integer. Floats, strings and negative values are rejected.
- A `needs_review` draft carries no amount.
- `as_of_time` must include a timezone.

Not implemented yet: the rule engine, the model call and tracing (issues #3 to #6). Nothing yet computes the amount in `DraftOutput`; only its shape is checked. The course cost supplied by the applicant is unverified for now. A cost verifier is planned for a later stage.

## Documentation

- [Research agenda](docs/research-agenda.md)
- [90-day roadmap](docs/roadmap.md)
- [Architecture](docs/architecture.md)
- [Research log](docs/research-log.md)
- [Contributor and AI-assisted development guidance](AGENTS.md)

## Status and limitations

Early implementation: the data schemas, a fictional policy and a synthetic example fixture exist (issue #2). The workflow, model call and tracing do not, and no experimental benchmarks have been run. This project uses fictional policies and synthetic data only. It is not a production-certified safety system, clinical decision tool, or compliance certification.

A license has not yet been selected. Public visibility alone does not grant an open-source license; licensing will be decided before inviting external reuse or contributions.
