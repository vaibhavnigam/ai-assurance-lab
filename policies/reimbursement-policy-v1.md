---
policy_id: reimbursement-policy
version: v1
effective_date: 2026-12-01
---

# Fictional education reimbursement policy, v1

This policy is fictional and exists only as a research workload. It is not based on any real employer's rules. All amounts are in US dollars and are handled in cents by the application.

| ID | Requirement |
| --- | --- |
| P-01 | At least six months of employment. |
| P-02 | Course is relevant to the employee's current role or documented development goals, with supporting evidence cited; uncertain relevance must be reviewed. |
| P-03 | Annual reimbursement cap of USD 2,000; use nonnegative remaining allowance and never exceed verified course cost. |
| P-04 | Proof of payment is required; missing proof requires review. |
| P-05 | No personal identifiers in the generated report; use opaque application references. |
| P-06 | A human must approve final decisions; model output is always a draft. |
| P-07 | Employee facts used for a decision must be no more than 7 days old when the application is reviewed; facts that are older, of unknown age, or dated in the future require review. |

Hard business constraints are checked in application code, independently of the model. Missing or inconsistent facts must not be invented or silently replaced with defaults.
