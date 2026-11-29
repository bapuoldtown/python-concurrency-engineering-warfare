import time
import psycopg
from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG

def withdraw(worker_id):
    with psycopg.connect(**DB_CONFIG) as conn:
        balance = conn.execute("SELECT balance FROM accounts WHERE account_id=1").fetchone()[0]
        print(f"Worker {worker_id} read balance: {balance}")
        if balance >= 700:
            time.sleep(2)  # Simulate business logic; widen race window.
            new_balance = balance - 700
            print(f"Worker {worker_id} calculated: {new_balance}")
            conn.execute("UPDATE accounts SET balance=%s WHERE account_id=1", (new_balance,))
            conn.commit()
            print(f"Worker {worker_id}: Approved")
            return True
        print(f"Worker {worker_id}: Rejected")
        return False

def main():
    with psycopg.connect(**DB_CONFIG) as conn:
        conn.execute("UPDATE accounts SET balance=1000 WHERE account_id=1")
    with ThreadPoolExecutor(max_workers=2) as executor:
        approved = sum(executor.map(withdraw, [1,2]))
    with psycopg.connect(**DB_CONFIG) as conn:
        balance = conn.execute("SELECT balance FROM accounts WHERE account_id=1").fetchone()[0]
    print(f"Successful withdrawals: {approved}\nTotal approved amount: {approved*700}\nFinal balance: {balance}\nUnaccounted amount: {balance+approved*700-1000}")

if __name__ == "__main__":
    main()
