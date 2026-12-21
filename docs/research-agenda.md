# Research agenda

## Primary thesis

Organizations deploying consequential AI systems may benefit from continuous, independent assurance: evaluation and control mechanisms supported by inspectable evidence, versioned dependencies, and explicit risk requirements.

## Technical hypothesis

A combination of deterministic checks, specialized small models, larger judges, and human review may deliver useful assurance at acceptable cost and latency. Model size and hosting strategy are empirical choices, not requirements.

## Research questions

| ID | Status | Question |
| --- | --- | --- |
| RQ-01 | Active | What trace information is necessary to understand and reconstruct an AI-assisted decision? |
| RQ-02 | Backlog | How reliably do deterministic checks, judges, and other independent evaluators identify incorrect decisions? |
| RQ-03 | Backlog | How can observed failures become reproducible regression tests, including replay with isolated dependencies? |
| RQ-04 | Backlog | Can a specialized small model detect a bounded category of unsafe behavior with acceptable false negatives and cost versus a larger judge? |
| RQ-05 | Backlog | How can evaluation scale without sacrificing required risk coverage or privacy? |
| RQ-06 | Backlog | How can validated evidence inform release and runtime decisions through independently enforced policies? |

## RQ-01: initial experiment

**Learning objective:** Instrument a multistage AI workflow, inspect trace structure and version metadata, and locate causes of incorrect recommendations.

**Baseline:** one fictional reimbursement policy, one application workflow, one model, 20 synthetic cases, locally hosted Phoenix. Compare an uninstrumented run (only application output available) with an instrumented run.

**Evidence to collect:** trace/span identifiers and parent relationships, step timing and status, sanitized inputs and outputs, observed model identifier, policy/prompt/application versions, tool results and errors, and structured recommendation. Record unavailable model versions explicitly. Never infer hidden model reasoning from a generated rationale.

**Method:** run correct, boundary, and controlled failure cases; manually review the records and determine which stage produced each known failure. Identify missing or overly sensitive telemetry. Document reconstruction versus re-execution limitations.

**Initial acceptance criteria:** all selected test cases have an identifiable root trace and required stage spans; a reviewer can locate known injected failures using the trace; the documented trace contract covers all selected version fields or explicitly records missing data; exported traces contain no credentials or seeded sensitive values. These establish a baseline on synthetic cases, not population-wide reliability.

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
