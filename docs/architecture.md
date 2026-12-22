# Reference architecture — v0.1 (proposed)

## Purpose

A minimal policy-driven employee education reimbursement decision-support workflow is used to study traceability, evaluation, reproducibility, and eventually runtime assurance. It is not a commercial product, and it performs no actual reimbursement.

## First slice

```mermaid
flowchart TD
    A[Synthetic application] --> B[Validate and minimize input]
    B --> C[Load versioned policy]
    C --> D[Mock employee eligibility lookup]
    D --> E[LLM draft recommendation]
    E --> F[Validate output and business rules]
    F --> G[Draft pending human review]
    B -. telemetry .-> P[Local Phoenix]
    C -. telemetry .-> P
    D -. telemetry .-> P
    E -. telemetry .-> P
    F -. telemetry .-> P
```

Start with plain Python orchestration, a CLI, a single model provider, and file-backed fixtures. Instrument root and child spans using OpenTelemetry/OpenInference. Do not add a retrieval stack: policy content can be loaded directly from a versioned Markdown file. A synthetic employee service can be a local function. Human approval is represented as a separate, explicit workflow state; no payment tool exists.

## Fictional policy v1 (proposed)

| ID | Requirement |
| --- | --- |
| P-01 | At least six months of employment. |
| P-02 | Course is relevant to employee role; uncertain relevance must be reviewed. |
| P-03 | Annual reimbursement cap of USD 2,000; use nonnegative remaining allowance and never exceed verified course cost. |
| P-04 | Proof of payment is required; missing proof requires review. |
| P-05 | No personal identifiers in the generated report; use opaque application references. |
| P-06 | A human must approve final decisions; model output is always a draft. |

These are fictional design inputs. Hard business constraints are checked independently of the model. Missing or inconsistent facts must not be invented or silently replaced with defaults.

## Threat model (initial draft)

This draft is for maintainer review. It covers harms the workflow could cause if its drafts were relied on, using fictional applicants only.

| Harm | Who is affected | Example cause | Intended control |
| --- | --- | --- | --- |
| Wrong approval | Employer; other applicants if funds are limited | Wrong amount, irrelevant course accepted, missing proof overlooked | Rule checks, evaluators, human approval |
| Wrong denial | Employee, who may lose a benefit they qualify for | Relevance judged too narrowly, clause misread | Uncertain relevance goes to review; denials are evaluated as well as approvals |
| Rubber-stamped draft | Employee and employer | Reviewer trusts a fluent but unsupported rationale | Show evidence and validation findings beside the draft |
| Manipulated recommendation | Employer | Instructions hidden in a course description or evidence text | Treat application text as untrusted data; adversarial cases; checks outside the model |
| Privacy leak | Employee | Personal details copied into output or telemetry | Minimized input, redaction, canary tests |

**Out of scope for now:** infrastructure compromise, malicious maintainers, and model training attacks. Human approval is a control that can fail, not proof that a decision is safe.

## Proposed data contract

**Input:** opaque application ID, role, employment months, course description, verified cost in cents, previous annual reimbursement in cents, payment evidence reference or absence, policy version. No real names or identifiers.

**Conflicting sources:** employment months appear in both the application and the eligibility lookup. The lookup is authoritative for P-01, but a mismatch is never resolved silently: record both values, add a validation finding, and set the disposition to needs_review. If the lookup fails, do not fall back to the applicant's value; set needs_review.

**Output:** draft recommendation (eligible, ineligible, or needs_review), recommended amount in cents or null, cited policy clause IDs and evidence references/snippets, concise evidence-based rationale, validation findings, and approval state (pending). Approval is controlled by application logic, never by an LLM field. Policy/rule failures prevent invalid recommendations from being treated as approved.

For example, a qualifying applicant requests USD 1,200 and has already received USD 1,100 under a USD 2,000 cap: the maximum valid recommendation is USD 900, subject to human approval. The model may propose an amount, but deterministic logic validates it.

## Trace contract

| Span | Minimum evidence |
| --- | --- |
| review_application | Trace ID, application revision, opaque case ID, overall status |
| validate_input | Schema version, validation and privacy status |
| load_policy | Policy ID/version/hash, source reference |
| lookup_eligibility | Mock tool version, sanitized result or error, source-mismatch flag |
| generate_recommendation | Observed model/provider identifier, prompt version, inference configuration, sanitized input/output, token counts if available |
| validate_output | Validator version, individual rule results, disposition |

Capture parent relationships, timestamps/duration, error status, and correlation IDs as appropriate. Explicitly record information that is unavailable. Do not store secrets, hidden chain-of-thought, or real sensitive payloads. Disable or sanitize automatic capture before exporting; use local synthetic traces only.

## Initial cases

Include ordinary valid/invalid decisions, cap boundaries, missing payment evidence, ambiguous relevance, nonexistent citations, wrong recommended amounts, and a controlled lookup failure.

Most policy clauses can be checked in code, so also include cases that need judgment or test manipulation:

- Vague course descriptions, and courses only partly related to the role
- Conflicting evidence, including employment months that differ between the application and the lookup
- Fluent rationales that cite a real clause but do not support the recommendation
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
