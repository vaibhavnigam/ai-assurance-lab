# Initial 90-day roadmap

Status: proposed, subject to findings. Work sequentially; defer future stages rather than opening multiple projects. Target approximately 10 hours per week.

| Period | Focus | Deliverable / exit criterion |
| --- | --- | --- |
| Week 1 | Reference workflow and Phoenix tracing | A runnable synthetic workflow; inspect complete traces and known failures; document RQ-01 findings. |
| Week 2 | Manual error analysis | Review traces, define failure categories, label examples, and identify candidate evaluations. |
| Week 3 | Evaluation baseline | Deterministic and LLM-based evaluations; compare against independently reviewed labels and document limitations. |
| Week 4 | Continuous assurance baseline | Convert selected failures into regression cases; compare versions and demonstrate an illustrative release gate. |
| Weeks 5–6 | Landscape and scale | Study Phoenix and related tools, Quail/AI-SQL, competing approaches; measure a small baseline and assess actual scaling needs. |
| Weeks 7–9 | Technical differentiation | Select one bounded question about evaluator reliability, efficient models, or risk-based routing; design and run a controlled comparison. |
| Weeks 10–13 | Validation and synthesis | Reproduce findings, document negatives and limitations, assess existing alternatives, and decide the next research question. |

No requirement to build a new product or custom assurance platform during this quarter. Later milestones depend on earlier results. Quail is a candidate for offline analytics, not a dependency for the first slice.

## Week 1: execution budget

| Task | Hours |
| --- | ---: |
| Define policy and input/output contracts | 1 |
| Implement minimal workflow | 2 |
| Set up local Phoenix and automatic instrumentation | 2 |
| Add custom spans and version metadata | 2 |
| Create 20 synthetic cases and inspect traces | 2 |
| Document findings and limitations | 1 |

Definition of done: a complete trace for a multistage execution is inspectable; a known incorrect recommendation can be localized; metadata and privacy limitations are recorded. If setup consumes longer than expected, prioritize one successful trace and one controlled failure before expanding the dataset.

## Weekly review

What did we learn? What evidence supports it? What was not verified? What surprised us? What should we stop doing? Does the next experiment advance the active research question?

Keep deferred ideas in the research agenda. Advance one question at a time.
