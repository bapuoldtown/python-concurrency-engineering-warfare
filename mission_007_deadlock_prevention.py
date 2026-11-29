import time
import psycopg

from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG


def transfer(worker_id, sender, receiver):

    # Always determine a consistent lock order.
    first, second = sorted([sender, receiver])

    with psycopg.connect(**DB_CONFIG) as conn:

        # Acquire the first lock.
        conn.execute(
            """
            SELECT balance FROM accounts
            WHERE account_id = %s
            FOR UPDATE
            """,
            (first,)
        )

        print(f"Worker {worker_id}: Locked account {first}")

        time.sleep(2)

        # Acquire the second lock.
        conn.execute(
            """
            SELECT balance FROM accounts
            WHERE account_id = %s
            FOR UPDATE
            """,
            (second,)
        )

        print(f"Worker {worker_id}: Locked account {second}")

        # Debit the actual sender.
        conn.execute(
            """
            UPDATE accounts
            SET balance = balance - 100
            WHERE account_id = %s
            """,
            (sender,)
        )

        # Credit the actual receiver.
        conn.execute(
            """
            UPDATE accounts
            SET balance = balance + 100
            WHERE account_id = %s
            """,
            (receiver,)
        )

        # Commit and release both locks.
        conn.commit()

        print(f"Worker {worker_id}: Transfer successful")

        return True


def main():

    # Reset both test accounts.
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

    # Verify final state.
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