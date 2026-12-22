# Initial 90-day roadmap

Status: proposed, subject to findings. Work sequentially; defer future stages rather than opening multiple projects. Target approximately 10 hours per week, about 130 hours in total. If started on 2026-12-21, day 90 is 2027-03-21.

## Day-90 success

One reproducible finding about when evaluators miss unsafe recommendations, written up with its dataset, method, negative results, and limitations, and critiqued by at least one person outside the project. A null result counts.

| Period | Focus | Deliverable / exit criterion |
| --- | --- | --- |
| Week 1 | Reference workflow and Phoenix tracing | A runnable synthetic workflow with one successful trace and one controlled failure inspected. |
| Week 2 | Threat model, prior work, and cases | Reviewed threat model; short notes on existing evaluator-reliability research and tools; 20 cases and a sealed failure key. |
| Week 3 | RQ-01 field-removal experiment | Diagnosis results for every condition; RQ-01 findings and limitations logged. |
| Weeks 4–5 | Error analysis and dataset | Failure categories; larger labeled dataset with a held-out split and second-person labels on a subset. |
| Weeks 6–10 | RQ-02 main study | Evaluators compared on held-out cases, with misses by harm category, overlap, uncertainty, and cost. |
| Weeks 11–13 | Validation and synthesis | Results reproduced from a clean checkout; write-up drafted; outside critique addressed; next question chosen. |

RQ-01 is active in Weeks 1–3 and RQ-02 from Week 4. No other research question becomes active this quarter.

**Deferred:** Quail and AI-SQL, specialized small models, replay infrastructure, and release gates. No requirement to build a new product or custom assurance platform during this quarter.

**Checkpoints:** at the end of Week 3, revise RQ-02 if prior work already answers it. At the end of Week 5, narrow the study to fewer harm categories if the unsafe-case target is out of reach.

## Week 1: execution budget

| Task | Hours |
| --- | ---: |
| Define policy and input/output contracts | 1 |
| Implement minimal workflow | 3 |
| Set up local Phoenix and automatic instrumentation | 2 |
| Add custom spans and version metadata | 2 |
| Inspect one successful trace and one controlled failure | 1 |
| Document findings and limitations | 1 |

Definition of done: a complete trace for a multistage execution is inspectable; a known incorrect recommendation can be localized; metadata and privacy limitations are recorded. The 20-case dataset moves to Week 2.

## Weekly review

What did we learn? What evidence supports it? What was not verified? What surprised us? What should we stop doing? Does the next experiment advance the active research question?

Keep deferred ideas in the research agenda. Advance one question at a time.
