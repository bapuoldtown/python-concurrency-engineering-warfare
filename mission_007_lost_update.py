import time
import psycopg

from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG


def withdraw(worker_id):

    # Each thread opens its own database connection.
    with psycopg.connect(**DB_CONFIG) as conn:

        # Step 1: Read the current balance.
        balance = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = 1"
        ).fetchone()[0]

        print(f"Worker {worker_id} read balance: {balance}")

        # Step 2: Check if sufficient balance exists.
        if balance >= 700:

            # Simulate time spent performing business logic.
            time.sleep(2)

            # Step 3: Calculate the new balance in Python.
            new_balance = balance - 700

            print(f"Worker {worker_id} calculated: {new_balance}")

            # Step 4: Update using the previously read balance.
            conn.execute(
                """
                UPDATE accounts
                SET balance = %s
                WHERE account_id = 1
                """,
                (new_balance,)
            )

            conn.commit()

            print(f"Worker {worker_id}: Approved")

            return True

        print(f"Worker {worker_id}: Rejected")

        return False


def main():

    # Reset balance before every experiment.
    with psycopg.connect(**DB_CONFIG) as conn:

        conn.execute(
            "UPDATE accounts SET balance = 1000 WHERE account_id = 1"
        )

    # Execute two concurrent withdrawals.
    with ThreadPoolExecutor(max_workers=2) as executor:

        results = list(executor.map(withdraw, [1, 2]))

    # Read the final committed database balance.
    with psycopg.connect(**DB_CONFIG) as conn:

        balance = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = 1"
        ).fetchone()[0]

    approved = sum(results)
    total_withdrawn = approved * 700
    discrepancy = balance + total_withdrawn - 1000

    print("\n--- FINAL RESULTS ---")
    print(f"Initial balance: 1000")
    print(f"Successful withdrawals: {approved}")
    print(f"Total approved amount: {total_withdrawn}")
    print(f"Final balance: {balance}")
    print(f"Unaccounted amount: {discrepancy}")


if __name__ == "__main__":
    main()