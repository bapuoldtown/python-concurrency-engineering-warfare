from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    start_http_server
)

TASKS_COMPLETED = Counter(
    "tasks_completed_total",
    "Total successfully completed tasks"
)

TASKS_FAILED = Counter(
    "tasks_failed_total",
    "Total failed tasks"
)

ACTIVE_TASKS = Gauge(
    "active_tasks",
    "Currently executing tasks"
)

TASK_DURATION = Histogram(
    "task_duration_seconds",
    "Individual task execution duration",
    buckets=(0.1, 0.25, 0.5, 0.75,
             1.0, 1.1, 1.25, 1.5, 2, 5, 10)
)


def start_metrics():
    start_http_server(8000)
    print("Metrics available on port 8000")