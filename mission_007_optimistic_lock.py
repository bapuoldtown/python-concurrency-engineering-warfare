import time
import psycopg

from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG


def withdraw(worker_id):

    # Allow a maximum of three attempts.
    for attempt in range(1, 4):

        with psycopg.connect(**DB_CONFIG) as conn:

            # Read balance and version.
            balance, version = conn.execute(
                """
                SELECT balance, version
                FROM accounts
                WHERE account_id = 1
                """
            ).fetchone()

            print(
                f"Worker {worker_id}: "
                f"Balance={balance}, Version={version}"
            )

            # Validate available balance.
            if balance < 700:
                print(f"Worker {worker_id}: Rejected")
                return False

            # Perform business logic without
            # holding an explicit row lock.
            time.sleep(2)

            new_balance = balance - 700

            # Update only if the version has not changed.
            cursor = conn.execute(
                """
                UPDATE accounts
                SET balance = %s,
                    version = version + 1
                WHERE account_id = 1
                AND version = %s
                """,
                (new_balance, version)
            )

            if cursor.rowcount == 1:

                conn.commit()

                print(f"Worker {worker_id}: Approved")
                return True

            # Someone else modified the record.
            conn.rollback()

            print(
                f"Worker {worker_id}: "
                f"Version conflict, attempt {attempt}"
            )

        # Retry by reading fresh database state.

    print(f"Worker {worker_id}: Retry limit exceeded")

    return False


def main():

    # Reset balance and version for our experiment.
    with psycopg.connect(**DB_CONFIG) as conn:

        conn.execute(
            """
            UPDATE accounts
            SET balance = 1000, version = 0
            WHERE account_id = 1
            """
        )

    # Execute concurrent withdrawals.
    with ThreadPoolExecutor(max_workers=2) as executor:

        results = list(executor.map(withdraw, [1, 2]))

    # Read the final database state.
    with psycopg.connect(**DB_CONFIG) as conn:

        balance, version = conn.execute(
            """
            SELECT balance, version
            FROM accounts
            WHERE account_id = 1
            """
        ).fetchone()

    print("\n--- FINAL RESULTS ---")
    print(f"Successful withdrawals: {sum(results)}")
    print(f"Final balance: {balance}")
    print(f"Final version: {version}")


if __name__ == "__main__":
    main()