# Observed evidence (transcribed from learner messages)
- Lost update: two approvals, total 1400, final balance 300, discrepancy 700.
- Atomic update: one approval, one rejection, final balance 300.
- Optimistic: both read version 0; worker 1 approved; worker 2 conflict then read balance 300/version 1 and rejected.
- Async: 9 tasks, backend PIDs 3796, 3797, 3798; first acquisition waits 0s, second ~2s, third ~4s; total 6.03s. Windows ProactorEventLoop failed before Selector policy correction.
- Pessimistic and sync pool: learner confirmed completion, detailed outputs not supplied.
- Deadlock and PgBouncer deployment: no verified execution output.
