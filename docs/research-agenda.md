# Research agenda

## Primary thesis

Organizations deploying consequential AI systems may benefit from continuous, independent assurance: evaluation and control mechanisms supported by inspectable evidence, versioned dependencies, and explicit risk requirements.

## Technical hypothesis

A combination of deterministic checks, specialized small models, larger judges, and human review may deliver useful assurance at acceptable cost and latency. Model size and hosting strategy are empirical choices, not requirements.

## Research questions

| ID | Status | Question |
| --- | --- | --- |
| RQ-01 | Active | What trace information is necessary to understand and reconstruct an AI-assisted decision? |
| RQ-02 | Next (main study) | When do deterministic checks, LLM judges, and human reviewers miss unsafe recommendations, and do they miss the same ones? |
| RQ-03 | Backlog | How can observed failures become reproducible regression tests, including replay with isolated dependencies? |
| RQ-04 | Backlog | Can a specialized small model detect a bounded category of unsafe behavior with acceptable false negatives and cost versus a larger judge? |
| RQ-05 | Backlog | How can evaluation scale without sacrificing required risk coverage or privacy? |
| RQ-06 | Backlog | How can validated evidence inform release and runtime decisions through independently enforced policies? |

## RQ-01: initial experiment

**Learning objective:** Instrument a multistage AI workflow, then describe which trace information helps a reviewer locate the cause of an incorrect recommendation.

**Setup:** one fictional reimbursement policy, one application workflow, one model, 20 synthetic cases, locally hosted Phoenix. Twenty cases across four conditions gives about five per condition, which supports debugging and a descriptive comparison, not reliability estimates.

**Conditions:** record each execution once, then derive every view from that recording.

| Condition | Reviewer sees |
| --- | --- |
| Output only | Final application output |
| Structured logs | Fixed projection of the full trace: the same events, evidence payloads, statuses, and timestamps as flat records, with span and parent identifiers and nesting removed |
| Full trace | Everything in the trace contract |
| Full trace minus one field group | Full trace without the group chosen in advance for that failure type |

Before any review, write down the field group to remove for each failure type (for example, policy version/hash for a stale-policy failure). Remove it everywhere it appears, including copies in other spans. Other field groups wait for a later experiment.

**Evidence to collect:** trace/span identifiers and parent relationships, step timing and status, sanitized inputs and outputs, observed model identifier, policy/prompt/application versions, tool results and errors, and structured recommendation. Record unavailable model versions explicitly. Never infer hidden model reasoning from a generated rationale.

**Method:**

1. Inject known failures from a written catalog and keep the answer key separate from the review material.
2. Have someone who did not inject the failures name the responsible stage and cause. If no second reviewer is available, randomize the injection with a script, seal the key, and record the weaker blinding as a limitation.
3. Match failure types and difficulty across conditions as closely as 20 cases allow. Never show the same reviewer the same case twice.
4. If a second blinded reviewer is available, have both review the same cases under different conditions, with counterbalanced assignments.
5. Record correct diagnosis, time taken, and "cannot determine" for every review.
6. Document reconstruction versus re-execution limitations and any overly sensitive telemetry.

**Interpretation:** findings are descriptive and apply only to the failures injected. With one reviewer, conditions are compared across different cases, so a missed diagnosis may reflect case difficulty rather than the missing field. Do not claim that a field is necessary from this experiment; report candidates for a later paired test.

**Initial acceptance criteria:** all selected cases have an identifiable root trace and required stage spans; every condition has recorded diagnosis results, including failures to diagnose; findings describe diagnosis results by condition and failure type, with counts; the trace contract covers all selected version fields or explicitly records missing data; exported traces contain no credentials or seeded sensitive values.

## RQ-02: planned main study

Starts only after RQ-01 findings are recorded. The design below is provisional.

**Compare:** deterministic checks, an LLM judge, and human reviewers on the same held-out cases. Report misses by harm category (see the [threat model](architecture.md#threat-model-initial-draft)) and the overlap between evaluators' misses.

**Also measure:** false positives, cost per evaluation, latency, throughput, timeouts and errors, and the volume sent to human review. Report a check that could not run separately from one that passed or failed, and never count it as a pass.

**Labels:** a second reviewer is not confirmed. Seek independent labels on a subset; report agreement and how disputes were resolved. If no one is available, state that labels come from one person and limit the conclusions accordingly. Reviewers in the human arm must not have created or labeled the cases. If none are eligible, omit the human comparison.

**Sample size:** the count of unsafe cases limits any claim about misses. Zero misses gives these one-sided 95% upper bounds on the true miss rate, assuming independent cases:

| Unsafe cases | Upper bound with zero misses |
| ---: | ---: |
| 20 | 13.9% |
| 60 | 4.9% |
| 100 | 3.0% |

**Target, not a requirement:** 60 unsafe held-out cases plus a comparable number of safe ones. Pilot with 20 unsafe and 20 safe cases first. Cases used to tune evaluators stay out of the final held-out set. Report uncertainty for the sample actually achieved. Near-duplicate cases generated from one template, and repeated traces, are not independent and do not count toward it.

**Workload benchmark:** after the accuracy comparison, run the same implementation on 100 synthetic traces, then 1,000, and optionally 10,000 if budget permits. Repeated traces are acceptable for throughput, latency, and cost, but not as accuracy evidence.

## Future experiment principles

Use independently labeled held-out cases; compare precision/recall, false negative rate by risk category, false positives, calibration where relevant, latency, throughput, and total evaluation cost. Include uncertainty and sample counts. Measure before optimizing. Do not assume any competitive gap until existing products and research have been evaluated.

## Reading and tools

- [Arize Phoenix](https://arize.com/docs/phoenix): initial tracing and evaluation foundation.
- [OpenTelemetry](https://opentelemetry.io/): telemetry standard.
- [OpenInference](https://github.com/Arize-ai/openinference): AI instrumentation conventions.
- [Hamel Husain's evals skills](https://github.com/hamelsmu/evals-skills): error analysis methodology.
- [Quail](https://github.com/fsdatalab/quail): future investigation of AI-SQL and large-scale evaluation.
- [Trace Analytics for Evals at Scale](https://maven.com/p/10ffa2/trace-analytics-for-evals-at-scale): background lesson.

Tools are candidates for research, not promised integrations.
