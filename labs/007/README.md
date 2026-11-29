# Mission 007 — Python database concurrency
Reconstructed from the course conversation, not copied from the learner's laptop. Run only against disposable test accounts. The scripts reset balances. Use Python 3.10+; from the repository root configure .env using .env.example (never commit .env), install dependencies with uv pip install "psycopg[binary]" psycopg-pool python-dotenv in a uv virtual environment, create the python_concurrency_lab database and execute setup.sql in that database. Run each script using uv run --no-project python labs/007/<filename>.py with the environment activated, or python directly in the activated environment.
## Sequence
1. mission_007_lost_update.py — unsafe read-modify-write; delay widens race window.
2. mission_007_atomic_update.py — conditional SQL and affected row count.
3. mission_007_pessimistic_lock.py — FOR UPDATE and lock duration.
4. mission_007_optimistic_lock.py — version comparison and bounded retry.
5. mission_007_deadlock.py — opposite lock ordering; one transaction may abort.
6. mission_007_deadlock_prevention.py — consistent ordering removes this circular wait.
7. mission_007_connection_pool.py — nine threads share three connections.
8. mission_007_async_db.py — nine tasks share three async connections.
Each script is independent and assumes READ COMMITTED. Version-aware writers must all maintain the version in a real application; these labs intentionally reset state between runs. The delay is illustrative, not a guaranteed scheduler. PgBouncer is covered conceptually in the website, not deployed by these scripts.
