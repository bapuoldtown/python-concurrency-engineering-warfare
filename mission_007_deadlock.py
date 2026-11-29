import time
import psycopg

from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG


def transfer(worker_id, sender, receiver):

    try:

        with psycopg.connect(**DB_CONFIG) as conn:

            # Lock the sender account first.
            conn.execute(
                """
                SELECT balance FROM accounts
                WHERE account_id = %s
                FOR UPDATE
                """,
                (sender,)
            )

            print(f"Worker {worker_id}: Locked account {sender}")

            # Simulate time spent performing business logic.
            time.sleep(2)

            print(f"Worker {worker_id}: Requesting account {receiver}")

            # Attempt to lock the receiver account.
            conn.execute(
                """
                SELECT balance FROM accounts
                WHERE account_id = %s
                FOR UPDATE
                """,
                (receiver,)
            )

            # Debit sender.
            conn.execute(
                """
                UPDATE accounts
                SET balance = balance - 100
                WHERE account_id = %s
                """,
                (sender,)
            )

            # Credit receiver.
            conn.execute(
                """
                UPDATE accounts
                SET balance = balance + 100
                WHERE account_id = %s
                """,
                (receiver,)
            )

            conn.commit()

            print(f"Worker {worker_id}: Transfer successful")

            return True

    except psycopg.errors.DeadlockDetected:

        print(f"Worker {worker_id}: DEADLOCK DETECTED")

        return False


def main():

    # Create or reset both accounts.
    with psycopg.connect(**DB_CONFIG) as conn:

        conn.execute(
            """
            INSERT INTO accounts (account_id, balance)
            VALUES (1, 1000), (2, 1000)
            ON CONFLICT (account_id)
            DO UPDATE SET balance = 1000
            """
        )

    # Execute transfers in opposite directions.
    with ThreadPoolExecutor(max_workers=2) as executor:

        t1 = executor.submit(transfer, 1, 1, 2)
        t2 = executor.submit(transfer, 2, 2, 1)

        results = [t1.result(), t2.result()]

    # Verify final database state.
    with psycopg.connect(**DB_CONFIG) as conn:

        accounts = conn.execute(
            """
            SELECT account_id, balance
            FROM accounts
            WHERE account_id IN (1, 2)
            ORDER BY account_id
            """
        ).fetchall()

    print("\n--- FINAL RESULTS ---")
    print(f"Successful transfers: {sum(results)}")
    print(f"Accounts: {accounts}")
    print(f"Total balance: {sum(a[1] for a in accounts)}")


if __name__ == "__main__":
    main()