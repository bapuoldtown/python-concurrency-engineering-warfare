import os
import psycopg

from getpass import getpass
from concurrent.futures import ThreadPoolExecutor, as_completed
from db_config import DB_CONFIG

def withdraw(worker_id, db_config):
     # Each thread gets its own database connection.
     with psycopg.connect(**db_config) as conn:
         # Let PostgreSQL check and deduct the balance.
        cursor = conn.execute(
            """
            UPDATE accounts
            SET balance = balance - 700
            WHERE account_id = 1
            AND balance >= 700
            """
        )

        # Number of rows successfully updated.
        success = cursor.rowcount ==1
        conn.commit()
        if success:
            print(f"Worker {worker_id}: Approved")
        else:
            print(f"Worker {worker_id}: Rejected")
        return success

def main():
    db_config = DB_CONFIG
    
    # Reset the account before the experiment.
    with psycopg.connect(**db_config) as conn:
        conn.execute(
            """
            UPDATE accounts
            SET balance = 1000
            WHERE account_id = 1
            """
        )
    
    # Submit two concurrent withdrawals.
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [
            executor.submit(withdraw, i, db_config)
            for i in range(1, 3)
        ]
        results = [f.result() for f in as_completed(futures)]
    
    # Read the final database balance.
    with psycopg.connect(**db_config) as conn:

        balance = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = 1"
        ).fetchone()[0]

    print(f"Successful withdrawals: {sum(results)}")
    print(f"Final balance: {balance}")


if __name__ == "__main__":
    main()