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

**Learning objective:** Instrument a multistage AI workflow, then measure which trace information a reviewer needs to locate the cause of an incorrect recommendation.

**Setup:** one fictional reimbursement policy, one application workflow, one model, 20 synthetic cases, locally hosted Phoenix. Twenty cases support debugging and a descriptive comparison, not reliability estimates.

**Conditions:** comparing full traces with output alone would show that traces help, not which parts are necessary. Compare:

| Condition | Reviewer sees |
| --- | --- |
| Output only | Final application output |
| Structured logs | Output plus ordinary structured logs, without trace structure |
| Full trace | Everything in the trace contract |
| Full trace minus one field group | One run per group: policy version/hash, tool result, prompt version and model configuration, validator results, sanitized input |

**Evidence to collect:** trace/span identifiers and parent relationships, step timing and status, sanitized inputs and outputs, observed model identifier, policy/prompt/application versions, tool results and errors, and structured recommendation. Record unavailable model versions explicitly. Never infer hidden model reasoning from a generated rationale.

**Method:**

1. Inject known failures from a written catalog and keep the answer key separate from the review material.
2. Have someone who did not inject the failures name the responsible stage and cause. If no second reviewer is available, randomize the injection with a script, seal the key, and record the weaker blinding as a limitation.
3. Show a reviewer each case under one condition only, and rotate conditions across cases, so that earlier exposure does not reveal the answer.
4. Record correct diagnosis, time taken, and "cannot determine" for every review.
5. Document reconstruction versus re-execution limitations and any overly sensitive telemetry.

**Interpretation:** a field group is a candidate for "necessary" for a failure type when removing it stops that failure from being diagnosed. Removing one group at a time can miss groups that substitute for each other. Results apply only to the failures injected.

**Initial acceptance criteria:** all selected cases have an identifiable root trace and required stage spans; every condition has recorded diagnosis results, including failures to diagnose; findings map field groups to the failure types that need them; the trace contract covers all selected version fields or explicitly records missing data; exported traces contain no credentials or seeded sensitive values.

## RQ-02: planned main study

Starts only after RQ-01 findings are recorded. The design below is provisional.

**Compare:** deterministic checks, an LLM judge, and human reviewers on the same held-out cases. Report misses by harm category (see the [threat model](architecture.md#threat-model-initial-draft)) and the overlap between evaluators' misses.

**Labels:** a second person independently labels a subset. Report agreement and how disputes were resolved. Reviewers in the human arm must not have created or labeled the cases. If none are available, drop that arm and say so.

**Sample size:** the count of unsafe cases limits any claim about misses. Zero misses gives these one-sided 95% upper bounds on the true miss rate, assuming independent cases:

| Unsafe cases | Upper bound with zero misses |
| ---: | ---: |
| 20 | 13.9% |
| 60 | 4.9% |
| 100 | 3.0% |

Proposed target: at least 60 unsafe held-out cases plus a comparable number of safe ones. Near-duplicate cases generated from one template are not independent and should not be counted as such.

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
