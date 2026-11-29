import time
import psycopg

from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG


def withdraw(worker_id):

    with psycopg.connect(**DB_CONFIG) as conn:

        print(f"Worker {worker_id}: Requesting row lock")

        # Read the balance AND acquire a row lock.
        balance = conn.execute(
            """
            SELECT balance FROM accounts
            WHERE account_id = 1
            FOR UPDATE
            """
        ).fetchone()[0]

        print(f"Worker {worker_id}: Acquired row lock")
        print(f"Worker {worker_id}: Read balance {balance}")

        if balance >= 700:

            # Simulate business logic while holding the lock.
            time.sleep(2)

            new_balance = balance - 700

            conn.execute(
                """
                UPDATE accounts
                SET balance = %s
                WHERE account_id = 1
                """,
                (new_balance,)
            )

            # Commit the update and release the lock.
            conn.commit()

            print(f"Worker {worker_id}: Approved")

            return True

        # End transaction and release the lock.
        conn.commit()

        print(f"Worker {worker_id}: Rejected")

        return False


def main():

    # Reset the account.
    with psycopg.connect(**DB_CONFIG) as conn:
        conn.execute(
            "UPDATE accounts SET balance = 1000 WHERE account_id = 1"
        )

    # Execute two concurrent withdrawals.
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(withdraw, [1, 2]))

    # Read the final balance.
    with psycopg.connect(**DB_CONFIG) as conn:
        balance = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = 1"
        ).fetchone()[0]

    print("\n--- FINAL RESULTS ---")
    print(f"Successful withdrawals: {sum(results)}")
    print(f"Final balance: {balance}")


if __name__ == "__main__":
    main()