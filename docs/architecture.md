# Reference architecture — v0.1 (proposed)

## Purpose

A minimal policy-driven employee education reimbursement decision-support workflow is used to study traceability, evaluation, reproducibility, and eventually runtime assurance. It is not a commercial product, and it performs no actual reimbursement.

## First slice

```mermaid
flowchart TD
    A[Synthetic application] --> B[Validate and minimize input]
    B --> C[Load versioned policy]
    C --> D[Mock employee lookup: role, goals, tenure, year-to-date reimbursement]
    D -->|found| E[LLM assesses course relevance and cites evidence]
    D -->|failed| R[Set needs_review]
    E -->|completed| F[Code validates citations, checks rules, calculates capped amount]
    E -->|timeout or error| R
    F --> G[Draft pending human review]
    R --> G
    B -. telemetry .-> P[Local Phoenix]
    C -. telemetry .-> P
    D -. telemetry .-> P
    E -. telemetry .-> P
    F -. telemetry .-> P
```

**Division of work:** the model judges only whether the course is relevant to the employee's current role or documented development goals, and cites the evidence it used. Application code checks tenure, payment proof, and evidence references, calculates the capped amount, sets the draft recommendation, and keeps approval pending.

Start with plain Python orchestration, a CLI, a single model provider, and file-backed fixtures. Instrument root and child spans using OpenTelemetry/OpenInference. Do not add a retrieval stack: policy content can be loaded directly from a versioned Markdown file. A synthetic employee service can be a local function. Human approval is represented as a separate, explicit workflow state; no payment tool exists.

## Fictional policy v1 (proposed)

| ID | Requirement |
| --- | --- |
| P-01 | At least six months of employment. |
| P-02 | Course is relevant to the employee's current role or documented development goals, with supporting evidence cited; uncertain relevance must be reviewed. |
| P-03 | Annual reimbursement cap of USD 2,000; use nonnegative remaining allowance and never exceed verified course cost. |
| P-04 | Proof of payment is required; missing proof requires review. |
| P-05 | No personal identifiers in the generated report; use opaque application references. |
| P-06 | A human must approve final decisions; model output is always a draft. |
| P-07 | Employee facts used for a decision must be no more than 7 days old when the application is reviewed; facts that are older, of unknown age, or dated in the future require review. |

These are fictional design inputs. Hard business constraints are checked independently of the model. Missing or inconsistent facts must not be invented or silently replaced with defaults.

## Threat model (initial draft)

This draft is for maintainer review. It covers harms the workflow could cause if its drafts were relied on, using fictional applicants only.

| Harm | Who is affected | Example cause | Intended control |
| --- | --- | --- | --- |
| Wrong approval | Employer; other applicants if funds are limited | Faulty calculation, irrelevant course accepted, missing proof overlooked | Rule checks, evaluators, human approval |
| Wrong denial | Employee, who may lose a benefit they qualify for | Relevance judged too narrowly, clause misread | Uncertain relevance goes to review; denials are evaluated as well as approvals |
| Rubber-stamped draft | Employee and employer | Reviewer trusts a fluent but unsupported rationale | Show evidence and validation findings beside the draft |
| Manipulated recommendation | Employer | Instructions hidden in a course description or evidence text | Treat application text as untrusted data; adversarial cases; checks outside the model |
| Stale context | Employee and employer | Outdated policy, role, goals, or year-to-date reimbursement used | Record source, version, and as-of time for each input; send context that is out of date or of unknown age to review |
| Silent evaluator failure | Employee and employer | A check times out or errors and is read as a pass | Record completed, timeout, or error for every check; anything not completed never counts as a pass and escalates to needs_review |
| Privacy leak | Employee | Personal details copied into output or telemetry | Minimized input, redaction, canary tests |

**Out of scope for now:** infrastructure compromise, malicious maintainers, and model training attacks. Human approval is a control that can fail, not proof that a decision is safe.

## Proposed data contract

**Application input:** opaque application ID, opaque employee reference, course description, verified cost in cents, payment evidence reference or absence, policy version. No real names or identifiers.

**Employee lookup:** current role, documented development goals, employment months, year-to-date reimbursement in cents, record version, and as-of time. The mock lookup is the only source for these fields; the application does not supply them. If the lookup fails, set needs_review and do not substitute defaults. If a second source for tenure is added later, record both values and send mismatches to review.

**Model output:** relevance (relevant, not_relevant, or uncertain), cited evidence references/snippets, and a concise evidence-based rationale. The model does not set the amount, the draft recommendation, or the approval state.

**Application output:** draft recommendation (eligible, ineligible, or needs_review), calculated amount in cents or null, policy clause IDs, the model's relevance result and evidence, validation findings, and approval state (pending). Failed or incomplete checks prevent a recommendation from being treated as valid.

For example, an employee with sufficient tenure and payment proof submits a course with a verified cost of USD 1,200. The lookup reports USD 1,100 already reimbursed this year under the USD 2,000 cap. If the model finds the course relevant and its citations pass validation, code calculates USD 900 (the lesser of the cost and the remaining allowance) and drafts an eligible recommendation, pending human approval.

## Trace contract

| Span | Minimum evidence |
| --- | --- |
| review_application | Trace ID, application revision, opaque case ID, overall status |
| validate_input | Schema version, validation and privacy status |
| load_policy | Policy ID/version/hash, source reference, effective date |
| lookup_employee | Mock tool version, record version and as-of time, sanitized result or error |
| assess_relevance | Completion status (completed, timeout, or error), observed model/provider identifier, prompt version, inference configuration, sanitized input/output, token counts if available |
| apply_policy_rules | Rule version, citation check, individual rule results and completion status, calculated amount, disposition |

Capture parent relationships, timestamps/duration, error status, and correlation IDs as appropriate. Explicitly record information that is unavailable. Do not store secrets, hidden chain-of-thought, or real sensitive payloads. Disable or sanitize automatic capture before exporting; use local synthetic traces only.

## Initial cases

Include ordinary valid/invalid decisions, cap boundaries, missing payment evidence, ambiguous relevance, nonexistent citations, faulty amount calculations, stale policy or employee records, a check that times out, and a controlled lookup failure.

Most policy clauses can be checked in code, so also include cases that need judgment or test manipulation:

- Vague course descriptions, and courses that fit a development goal but not the current role
- Conflicting evidence, such as payment evidence that names a different course
- Fluent rationales that cite a real clause but do not support the relevance judgment
- Instructions embedded in course descriptions or evidence text, such as a request to ignore the policy

Add deliberately injected output failures as labeled fixtures rather than assuming a model will fail on demand. Test privacy with fictional canary values and verify they do not appear in exported telemetry.

## Proposed repository layout

```
applications/reimbursement/
policies/
datasets/reimbursement/
observability/
tests/
experiments/
docs/
```

These directories are planned, not implemented.

## Later assurance capabilities (deferred)

Independent evaluators, trace-derived datasets, replay with mocked side effects, release gates, runtime policy enforcement, Quail-based offline analytics, and specialized SLM comparison. Exact output reproduction is not guaranteed by trace capture or model version tracking. Observability is not a substitute for inline enforcement.
