# Python Concurrency Engineering Warfare

Learn Python concurrency from shared memory to distributed database correctness. Each lesson follows problem → experiment → solution → trade-offs → checkpoint.

## Curriculum

1. Synchronous execution, threads and I/O-bound workloads
2. Process pools, CPU-bound workloads and separate memory
3. Mutex, RLock, semaphore and barrier
4. Asyncio, blocking versus nonblocking I/O
5. Thread queues and asyncio queues, bounded work and backpressure
6. Production concurrency and measurement
7. PostgreSQL concurrency: lost update, atomic SQL, pessimistic locking, optimistic locking, deadlocks, consistent lock ordering, connection pooling, PgBouncer and async database access.

## Learning arena

Open `index.html` in a browser for the interactive course. It is a static simulation, not a live database or Kubernetes cluster. The site contains revision notes, adjustable experiments, and checkpoints.

## Local lab setup

Use Python 3.10+ and uv. Run `uv init` if starting in an empty local lab directory, then `uv add "psycopg[binary]" psycopg-pool python-dotenv`. Create a dedicated PostgreSQL database `python_concurrency_lab` and configure environment variables PGHOST, PGPORT, PGDATABASE, PGUSER, PGPASSWORD. Never commit `.env`. Run exercises only on disposable test data.

## Evidence

Observed in the learning session: lost update approved 2 withdrawals against ₹1,000 with final balance ₹300; atomic update approved 1; optimistic update detected a conflict and ended at version 1; async pool served 9 tasks using 3 backend PIDs in 6.03 seconds. Pessimistic locking and synchronous pooling were learner-confirmed, without detailed logs. Deadlock and PgBouncer deployment are not independently verified. No raw local files are claimed to be uploaded.

Built for the passion of learning.
