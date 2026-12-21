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

## Documentation

- [Research agenda](docs/research-agenda.md)
- [90-day roadmap](docs/roadmap.md)
- [Architecture](docs/architecture.md)
- [Research log](docs/research-log.md)
- [Contributor and AI-assisted development guidance](AGENTS.md)

## Status and limitations

Planning stage: no application code or experimental benchmarks have been implemented yet. This project uses fictional policies and synthetic data only. It is not a production-certified safety system, clinical decision tool, or compliance certification.

A license has not yet been selected. Public visibility alone does not grant an open-source license; licensing will be decided before inviting external reuse or contributions.
