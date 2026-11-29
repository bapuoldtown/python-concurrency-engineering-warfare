import time
import psycopg
from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG

def withdraw(worker_id):
    with psycopg.connect(**DB_CONFIG) as conn:
        print(f"Worker {worker_id}: Requesting row lock")
        balance = conn.execute("SELECT balance FROM accounts WHERE account_id=1 FOR UPDATE").fetchone()[0]
        print(f"Worker {worker_id}: Acquired row lock; balance {balance}")
        if balance >= 700:
            time.sleep(2)
            conn.execute("UPDATE accounts SET balance=%s WHERE account_id=1",(balance-700,))
            conn.commit()
            print(f"Worker {worker_id}: Approved")
            return True
        conn.commit()
        print(f"Worker {worker_id}: Rejected")
        return False

def main():
    with psycopg.connect(**DB_CONFIG) as conn:
        conn.execute("UPDATE accounts SET balance=1000 WHERE account_id=1")
    with ThreadPoolExecutor(max_workers=2) as executor:
        approved = sum(executor.map(withdraw,[1,2]))
    with psycopg.connect(**DB_CONFIG) as conn:
        balance = conn.execute("SELECT balance FROM accounts WHERE account_id=1").fetchone()[0]
    print(f"Successful withdrawals: {approved}\nFinal balance: {balance}")

if __name__ == "__main__":
    main()
