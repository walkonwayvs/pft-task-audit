# Post Fiat Task Audit — task_d932d4aba54952da2feda7798f0f22a3

**Verdict: CONSISTENT**

- Displayed status: refused
- Events audited: 2
- Generated (UTC): 2026-07-05T07:39:56Z
- Events fingerprint (SHA-256): `6b6502aeb45358a3b8de11f5244cc680810222a3f6c1b93fac79d02816c7e5bb`
- Tool: pft-task-audit v1.0

## Checks

| Check | Result | Detail |
|---|---|---|
| C1_events_present | PASS | 2 event(s) loaded; schemas: pf.task.offer.v1, pf.task.update.v1 |
| C2_single_task | PASS | all events share task_id task_d932d4aba54952da2feda7798f0f22a3 |
| C3_transition_chain | PASS | event chain is contiguous and all transitions are legal |
| C4_status_backed | PASS | displayed status 'refused' matches the final event's status_after |
| C5_terminal_origin | PASS | terminal status 'refused' recorded by a user-initiated event (reason: No access to the reward-pipeline backend or a test environment to reproduce payout behavior; can offer incident-pattern analysis but not reproduced diagnostic evidence.) |
| C6_reward_linkage | SKIP | task is not rewarded |

**5/6 checks passed.**

_Scope: consistency of public forensic events only; not a fraud or funds check._
