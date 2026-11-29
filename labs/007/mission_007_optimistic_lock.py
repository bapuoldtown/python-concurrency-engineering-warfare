import time
import psycopg
from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG

def withdraw(worker_id):
    for attempt in range(1,4):
        with psycopg.connect(**DB_CONFIG) as conn:
            balance, version = conn.execute("SELECT balance,version FROM accounts WHERE account_id=1").fetchone()
            print(f"Worker {worker_id}: Balance={balance}, Version={version}")
            if balance < 700:
                print(f"Worker {worker_id}: Rejected")
                return False
            time.sleep(2)
            cursor = conn.execute("UPDATE accounts SET balance=%s,version=version+1 WHERE account_id=1 AND version=%s",(balance-700,version))
            if cursor.rowcount == 1:
                conn.commit()
                print(f"Worker {worker_id}: Approved")
                return True
            conn.rollback()
            print(f"Worker {worker_id}: Version conflict, attempt {attempt}")
    print(f"Worker {worker_id}: Retry limit exceeded")
    return False

def main():
    with psycopg.connect(**DB_CONFIG) as conn:
        conn.execute("UPDATE accounts SET balance=1000,version=0 WHERE account_id=1")
    with ThreadPoolExecutor(max_workers=2) as executor:
        approved = sum(executor.map(withdraw,[1,2]))
    with psycopg.connect(**DB_CONFIG) as conn:
        balance,version = conn.execute("SELECT balance,version FROM accounts WHERE account_id=1").fetchone()
    print(f"Successful withdrawals: {approved}\nFinal balance: {balance}\nFinal version: {version}")

if __name__ == "__main__":
    main()
