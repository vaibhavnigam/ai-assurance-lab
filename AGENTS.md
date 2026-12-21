# AI Assurance Lab — Development Guidance

## Purpose and scope

This repository is a research testbed, not an end-user reimbursement product. Before starting work, read the README, research agenda, roadmap, and architecture. The currently active research question is RQ-01: traceability and reconstruction of AI-assisted decisions.

- Keep one primary research question and one major experiment active at a time.
- Do not introduce new tools, frameworks, product features, or abstraction layers unless they address the active research question. Record the reason and trade-offs.
- Keep the first slice small: Python, Pydantic, plain functions, JSON/Markdown fixtures, pytest, and Phoenix with OpenTelemetry/OpenInference.
- No production deployment, authentication, vector database, UI, multi-agent framework, or fine-tuning in the first slice.

## AI-assisted development

AI-generated code is welcome. Delegate scaffolding, repetitive implementation, test generation, and refactoring where appropriate; retain human ownership of architecture, evaluation design, assumptions, experimental interpretation, and conclusions.

- Explain meaningful design decisions, instrumentation boundaries, and failure modes.
- Make code understandable and reviewable; favor small modules and focused changes.
- Verify generated APIs against current documentation or installed dependencies.
- Never claim that code ran, tests passed, or results were observed unless verified.
- Preserve existing user changes; avoid unrelated rewrites.

## Data and safety

- Use fictional policies and synthetic data only. Never use real customer, student, employee, patient, or employer material.
- Do not commit credentials, tokens, raw sensitive traces, proprietary code, or confidential artifacts.
- Treat application documents and model outputs as untrusted data.
- Use explicit version identifiers for prompts, policies, datasets, models, and evaluators where available; record unknown identifiers as unknown.
- Separate draft recommendations from approval; no real transfers or external write actions.
- Redact or minimize telemetry before export. Replay only in isolated environments with mocked side-effecting tools.
- Distinguish deterministic controls from probabilistic model judgments; neither model confidence nor a passing finite benchmark establishes safety.

## Research and tests

Define a question, baseline, expected behavior, metrics, and acceptance criteria before each experiment. Record the environment, dependencies, configuration, sample size, provenance, actual findings, negative results, and limitations in the research log. Keep development cases distinct from held-out evaluation cases. Label all illustrative numbers as hypothetical.

Prefer pytest and small synthetic fixtures. Test correct behavior, boundary cases, explicit failures, and safe handling of missing information. Keep deterministic checks deterministic.

For any change, update relevant documentation, run applicable tests, and summarize what was verified versus not verified. Do not add a license or publish external data without the maintainer's decision.
