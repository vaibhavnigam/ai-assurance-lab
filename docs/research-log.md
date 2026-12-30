# Research log

This is an append-only record of decisions, experiments, findings, and limitations. Distinguish plans and hypotheses from measured results.

## Entry 001 — Research foundation

**Status:** planned; no experiment executed.

**Decision:** use a fictional education reimbursement review workflow as a reference workload, rather than building a commercial domain application. Use existing observability tooling before considering custom infrastructure.

**Active question:** RQ-01 — What trace information is necessary to understand and reconstruct an AI-assisted decision?

**Rationale:** a bounded policy workflow exposes both deterministic business-rule failures and semantic judgment failures while avoiding real sensitive data and domain-specific product complexity.

**Next step:** implement a minimal workflow, run it locally with Phoenix instrumentation, and review the resulting traces.

**Evidence/results:** none yet. All example outputs, targets, and metrics in the initial documents are proposals, not experimental results.

## Entry 002 — Plan revision

**Status:** proposed; no experiment executed. Dated 2026-12-21.

**Decision:** test RQ-01 by removing one trace field group at a time, make RQ-02 the main study, add a threat model, and defer Quail, small models, replay infrastructure, and release gates.

**Rationale:** comparing full traces with output alone cannot show which fields are necessary. The earlier first four weeks also spanned several research questions, and 20 cases are too few to estimate evaluator miss rates.

**Evidence/results:** none. This entry records a planning change only.

## Entry 003 — Plan revision after maintainer review

**Status:** proposed; no experiment executed. Dated 2026-12-21. Supersedes the RQ-01 comparison design in Entry 002.

**Decision:** limit the model to judging course relevance, with code handling rules, amounts, and approval state. Compare four trace conditions in RQ-01 and treat the findings as descriptive. Add operational measures and a workload benchmark to RQ-02. Treat 60 unsafe held-out cases as a target, starting with a 40-case pilot.

**Rationale:** eight conditions left two or three of the 20 cases per condition. Labeling 120 cases would use the whole Weeks 4–5 budget, and a second reviewer is not confirmed.

**Evidence/results:** none. This entry records a planning change only.

## Entry 004 — Freshness threshold added to policy v1

**Status:** decided; no experiment executed. Dated 2026-12-30.

**Decision:** the maintainer chose a 7-day freshness limit for employee facts and added it to the fictional policy as clause P-07. Facts older than 7 days, of unknown age, or dated in the future send the application to review. Policy v1 was edited in place instead of creating v2.

**Rationale:** the threat model lists stale context as a harm, and the lookup's `as_of_time` makes age measurable. A single explicit number keeps the first slice simple, since real-world freshness rules are more complicated. Keeping the number in the versioned policy file lets a trace record which rule applied. v1 was changed in place because no workflow, trace or experiment had used it yet. From the first recorded run, a policy change needs a new version.

**Evidence/results:** none. The 7-day value is a design choice for a fictional policy, not a finding. The policy test checks that clause P-07 exists, not its wording. The rule itself is not yet implemented or tested; that comes with issue #3.

## Entry template

Copy this section for each experiment.

- Date / experiment ID:
- Research question:
- Hypothesis:
- Baseline and candidate:
- Dataset version, sample count, and labeling method:
- Code revision, model identifiers, prompt and policy versions:
- Environment and dependency versions:
- Procedure / commands:
- Metrics and acceptance criteria:
- Observed results (including negative results):
- Artifacts and reproduction instructions:
- Limitations / unknowns:
- Decision and next action:
