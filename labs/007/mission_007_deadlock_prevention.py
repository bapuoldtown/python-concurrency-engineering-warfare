import time
import psycopg
from concurrent.futures import ThreadPoolExecutor
from db_config import DB_CONFIG

def transfer(worker_id,sender,receiver):
    first,second = sorted([sender,receiver])
    try:
        with psycopg.connect(**DB_CONFIG) as conn:
            conn.execute("SELECT balance FROM accounts WHERE account_id=%s FOR UPDATE",(first,))
            print(f"Worker {worker_id}: Locked account {first}")
            time.sleep(2)
            print(f"Worker {worker_id}: Requesting account {second}")
            conn.execute("SELECT balance FROM accounts WHERE account_id=%s FOR UPDATE",(second,))
            conn.execute("UPDATE accounts SET balance=balance-100 WHERE account_id=%s",(sender,))
            conn.execute("UPDATE accounts SET balance=balance+100 WHERE account_id=%s",(receiver,))
            conn.commit()
            print(f"Worker {worker_id}: Transfer successful")
            return True
    except psycopg.errors.DeadlockDetected:
        print(f"Worker {worker_id}: DEADLOCK DETECTED")
        return False

def main():
    with psycopg.connect(**DB_CONFIG) as conn:
        conn.execute("INSERT INTO accounts(account_id,balance) VALUES (1,1000),(2,1000) ON CONFLICT(account_id) DO UPDATE SET balance=1000")
    with ThreadPoolExecutor(max_workers=2) as executor:
        a=executor.submit(transfer,1,1,2)
        b=executor.submit(transfer,2,2,1)
        approved=sum([a.result(),b.result()])
    with psycopg.connect(**DB_CONFIG) as conn:
        accounts=conn.execute("SELECT account_id,balance FROM accounts WHERE account_id IN (1,2) ORDER BY account_id").fetchall()
    print(f"Successful transfers: {approved}\nAccounts: {accounts}\nTotal balance: {sum(a[1] for a in accounts)}")

if __name__ == "__main__":
    main()
