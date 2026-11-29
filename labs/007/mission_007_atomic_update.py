import psycopg
from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG

def withdraw(worker_id):
    with psycopg.connect(**DB_CONFIG) as conn:
        cursor = conn.execute("UPDATE accounts SET balance=balance-700 WHERE account_id=1 AND balance>=700")
        success = cursor.rowcount == 1
        conn.commit()
        print(f"Worker {worker_id}: {'Approved' if success else 'Rejected'}")
        return success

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
