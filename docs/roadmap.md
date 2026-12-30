# Initial 90-day roadmap

Status: proposed, subject to findings. Work sequentially; defer future stages rather than opening multiple projects. Target approximately 10 hours per week for this lab, about 130 hours in total, plus about 4 hours per week for separate leadership work that is not tracked in this repo (provisional; may change). If started on 2026-12-21, day 90 is 2027-03-21.

## Day-90 success

One reproducible finding about when evaluators miss unsafe recommendations, written up with its dataset, method, negative results, and limitations. A null result counts. Critique from someone outside the project is a goal before publication.

| Period | Focus | Deliverable / exit criterion |
| --- | --- | --- |
| Week 1 | Reference workflow and Phoenix tracing | A runnable synthetic workflow with one successful trace and one controlled failure inspected. |
| Week 2 | Threat model, prior work, and cases | Reviewed threat model; short notes on existing evaluator-reliability research and tools; 20 cases and a sealed failure key. |
| Week 3 | RQ-01 trace comparison | Diagnosis results for all four conditions; descriptive RQ-01 findings and limitations logged. |
| Weeks 4–5 | Error analysis and dataset | Failure categories; labeled pilot of 20 unsafe and 20 safe cases; separate held-out set started, working toward 60 unsafe cases; independent labels on a subset if a second reviewer is available. |
| Weeks 6–8 | RQ-02 evaluator comparison | Evaluators compared on held-out cases, with misses by harm category, overlap, false positives, incomplete checks, and uncertainty. |
| Weeks 9–10 | RQ-02 workload benchmark | Same implementation run on 100, then 1,000, and optionally 10,000 synthetic traces; cost, latency, throughput, timeouts, and human review volume reported. |
| Weeks 11–13 | Validation and synthesis | Results reproduced from a clean checkout; write-up drafted; outside critique sought and addressed; next question chosen. |

RQ-01 is active in Weeks 1–3 and RQ-02 from Week 4. No other research question becomes active this quarter.

**Deferred:** Quail and AI-SQL, specialized small models, new infrastructure (including replay), and release gates. No requirement to build a new product or custom assurance platform during this quarter.

**Checkpoints:** at the end of Week 3, revise RQ-02 if prior work already answers it. At the end of Week 5, narrow the study to fewer harm categories if needed and report uncertainty for the sample actually achieved.

**Labeling budget:** at ten minutes each, the 40-case pilot takes about 7 hours of the 20 available in Weeks 4–5. A full 120-case set would take all 20, before any independent review or revisions, so 60 unsafe held-out cases is a target rather than an exit criterion.

**Second reviewer:** not confirmed. RQ-01 falls back to scripted randomized injection with a sealed key. RQ-02 falls back to single-person labels with that limitation stated, and omits the human comparison if no eligible reviewers are available.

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
