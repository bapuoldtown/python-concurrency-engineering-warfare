import threading 
from concurrent.futures import ThreadPoolExecutor
class BankAccount:
    def __init__(self):
        self.lock = threading.RLock()
        # Reentrant lock protecting account balance.
        self.balance = 1000
    def get_balance(self):
        #We make the same thread acquire Rlock again
        with self.lock:
            return self.balance
    def withdraw(self, balance):
        # Reject invalid withdrawal amounts.
        if balance <=0 :
            raise ValueError("Amount must be positive")
        # First lock acquisition.
        with self.lock:
             # Nested lock acquisition.
            current_balance = self.get_balance()
            if current_balance >= balance:
                print(
                    f"{threading.current_thread().name} | "
                    f"Withdrawn: {balance} | "
                    f"Remaining: {self.balance}"
                )
                return  True
            print("Withdrawal rejected: insufficient balance")
            return False

if __name__ == '__main__':
    account = BankAccount()
    print(f"Initial balance: {account.get_balance()}")
    with ThreadPoolExecutor(max_workers=5) as executor:
        result = list(executor.map(account.withdraw, [300]*5))
    print(f"Successful withdrawals: {sum(result)}")
    print(f"Failed withdrawals: {result.count(False)}")
    print(f"Final balance: {account.get_balance()}")