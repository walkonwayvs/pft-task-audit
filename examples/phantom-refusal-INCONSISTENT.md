# Post Fiat Task Audit — task_95a6572625aeecc6d90a43e01cb44eb1

**Verdict: INCONSISTENT**

- Displayed status: refused
- Events audited: 1
- Generated (UTC): 2026-07-05T07:39:56Z
- Events fingerprint (SHA-256): `cd1c6c55a4e340dd3d61c59e9dcdc1850609dedcc0abb4bb9263938d6c59c149`
- Tool: pft-task-audit v1.0

## Checks

| Check | Result | Detail |
|---|---|---|
| C1_events_present | PASS | 1 event(s) loaded; schemas: pf.task.offer.v1 |
| C2_single_task | PASS | all events share task_id task_95a6572625aeecc6d90a43e01cb44eb1 |
| C3_transition_chain | PASS | event chain is contiguous and all transitions are legal |
| C4_status_backed | FAIL | PHANTOM STATUS: displayed status 'refused' has no backing event (final event status_after is 'proposed') |
| C5_terminal_origin | FAIL | terminal status 'refused' but no event records that transition |
| C6_reward_linkage | SKIP | task is not rewarded |

**3/6 checks passed.**

_Scope: consistency of public forensic events only; not a fraud or funds check._
