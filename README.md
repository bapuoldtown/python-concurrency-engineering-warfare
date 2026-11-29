# Python Concurrency Engineering Warfare

Created by Guru · Built for the passion of learning.

[Interactive learning arena](https://python-concurrency-engineering-warfare-bapuoldtown.vercel.app)

## Start here

Clone this repository, install Python 3.10+ and uv, then run `uv sync`. All original Python experiments live at the repository root. Run one at a time using `uv run python -u <filename>.py`. Instrumented experiments keep the metrics endpoint running; press Ctrl+C before starting the next.

## Mission map

| Mission | Original scripts | Evidence |
|---|---|---|
| 001 Sync | mission_001_sync.py | [Partial capture](evidence/001-sync/terminal-output.txt) |
| 002 Threads | mission_002_threadpool.py | [Terminal](evidence/002-threadpool/terminal-output.txt) |
| 003 Processes | mission_003_processpool.py, mission_003_processpool_metrics.py | [Benchmark](evidence/003-processpool/terminal-output.txt), [Metrics](evidence/003-processpool/metrics-output.txt) |
| 004 Mutex/RLock | mutex_experiment.py, mutex_solution.py, mission_004_rlock.py, mission_004_rlock_banking.py | [RLock](evidence/004-mutex/rlock-output.txt), [Banking](evidence/004-mutex/banking-output.txt) |
| 005 Semaphore | mission_005_semaphore.py | [Terminal](evidence/005-semaphore/terminal-output.txt) |
| 006 Asyncio | mission_006_asyncio.py, asyncio_queue_simple.py | [Asyncio](evidence/006-asyncio/terminal-output.txt); no queue capture |
| 007 PostgreSQL | mission_007_*.py | [Database evidence](evidence/007-database-concurrency/) |

## Database setup

Create a dedicated disposable PostgreSQL database named python_concurrency_lab. Configure PGHOST, PGPORT, PGDATABASE, PGUSER and PGPASSWORD using .env (never commit it); see .env.example. Execute [setup.sql](setup.sql) in that database. The scripts reset balances; never run on production data. The experiments assume READ COMMITTED. Version-aware writers must maintain version consistently. Sleeps widen race windows but do not guarantee scheduling.

## Observability

Run `docker compose up -d`. Prometheus: http://127.0.0.1:9090; Grafana: http://127.0.0.1:3300. Python exports metrics at port 8000; Prometheus scrapes every two seconds using host.docker.internal (Docker Desktop). Grafana queries Prometheus. See [compose.yml](compose.yml) and [observability](observability/). Counters retain events while process lives; gauges can miss short-lived changes between scrapes. Stop services with `docker compose down`.

## Evidence and caveats

The sync capture ends before completion. Threads completed 1110 tasks in 223.923s. CPU benchmark: sync 12.495s, threads 14.947s, processes 6.608s. Semaphore: 20.173s. Asyncio: 100 tasks in 1.061s. These are individual local runs, not universal benchmarks.

Known original code issues: sync throughput uses 30 instead of actual task count; RLock banking approves without deducting the balance (confirmed by evidence). These are retained as teaching examples. Database captures verify lost update, atomic SQL, pessimistic and optimistic locking. Deadlock and pool captures are not uploaded. PgBouncer is conceptual. The website simulates execution, not a live database.
