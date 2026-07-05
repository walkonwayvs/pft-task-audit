# Post Fiat Task Audit — task_c66958996a31a84e8b94d2d03b9fc8a9

**Verdict: CONSISTENT**

- Displayed status: rewarded
- Events audited: 6
- Generated (UTC): 2026-07-05T07:39:56Z
- Events fingerprint (SHA-256): `b1a1ef19426aad65d87eb0c8bf36702c4ea3e8dee25f4b8b109f1b35b15e4c00`
- Tool: pft-task-audit v1.0

## Checks

| Check | Result | Detail |
|---|---|---|
| C1_events_present | PASS | 6 event(s) loaded; schemas: pf.task.offer.v1, pf.task.submission.v1, pf.task.update.v1 |
| C2_single_task | PASS | all events share task_id task_c66958996a31a84e8b94d2d03b9fc8a9 |
| C3_transition_chain | PASS | event chain is contiguous and all transitions are legal |
| C4_status_backed | PASS | displayed status 'rewarded' matches the final event's status_after |
| C5_terminal_origin | PASS | terminal status 'rewarded' recorded by a system-initiated event (reason: Task verified and rewarded.) |
| C6_reward_linkage | PASS | reward event present; supplied tx/amount recorded for cross-check (tx=n/a, amount=3500) |

**6/6 checks passed.**

_Scope: consistency of public forensic events only; not a fraud or funds check._
