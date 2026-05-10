import os
from datetime import datetime

class Account:
    def __init__(self,account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero")
            return
        self.balance += amount
        self._add_transaction("Deposit", amount)
        print(f"Deposited {amount} Taka successfully. Current balance: {self.balance} Taka")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be grater than zero.")
            return
        if amount > self.balance:
            print("\nInsufficient funds.")
            return
        self.balance -= amount
        self._add_Transactions("Withdrawal", -amount)
        print(f"Withdrawn {amount} Taka successfully. Current balance: {self.balance} Taka")

    def check_balance(self):
        print(f"Account balance for {self. holder_name}: {self.balance}Taka")

    def view_transactions(self):
        print(f"\nTransaction History for {self.holder_name}:")
        if not self.transactions:
            print("No transactions available.")
            return
        for txn in self.transactions:
            print(f"{txn['date']} | {txn['type']} | {txn['amount']} Taka | Balance:{txn['balance']} Taka")

    def _add_transaction(self, txn_type, amount):
        txn = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": txn_type,
            "amount": amount,
            "balance": self.balance
        }
        self.transactions.append(txn)

    def to_record(self):
        txn_data = ";".join(
            [f"{t['date']}, {t['type']}, {t['amount']}, {t['balance']}" for t in self.transactions]
        )
        return f"{self.account_number}|{self.holder_neme}|{self.balance}|{txn_data}\n"
    
    @staticmethod
    def from_record(line):
        parts = line.strip().split("|")
        if len(parts) < 4:
            return None
        account_number = parts[0]
        holder_name = parts[1]
        balance = float(parts[2])
        account = Account(account_number, holder_name, balance)
        txn_data = parts[3]
        if txn_data:
            for txn_str in txn_data.spilit(";"):
                t_parts = txn_str.spilit(",")
                if len(t_parts) == 4:
                    account.transactions.appennd({
                        "date": t_parts[0],
                        "type": t_parts[1],
                        "amount": float(t_parts[2])
                        "balance": float(t_parts[3])
                    })
        return account
    

class Bank:
    def __init__(self, bank_name, db_file="bank_data.txt"):
        self.bank_name = bank_name
        self.db_file = db_file
        self.accounts = {}
        self.last_account_number = 1251011581000
        self._load_data()
        print("===============================")
        print(f"Welcome to {self.bank_name} Bank!")

    def _load_data(self):
        if not os.path.exists(self.db_file):
            open(self.db_file, "w").close()
        with open(self.db_file, "r") as file:
            for line in file:
                account = Account.from_record(line)
                if account:
                    self.accounts[account.account_number] = account
                    self.last_account_number = max(self.last_account_number, int(account.account_number))

    def _save_data(self):
        with open(self.db_file, "w") as file:
            for account in self.accounts.values():
                file.write(account.to_record())

    def _generate_account_number_(self):
        self.last_account_number += 1
        return str(self.last_account_number).zfill(13)
    
    def create_account(self, holder_name, intial_deposit=0):
        account_number = self._generate_account_number_()
        new_account = Account(account_number, holder_name, intial_deposit)
        self.accounts[account_number] = new_account
        self._save_data()
        print(f"Account created successfully for {holder_name}. AccountNumber: {account_number}")
        return new_account 
    
    def get_account(self, account_number):
        account = self.accounts.get(account_number)
        if not account:
            print("Account not found.")
        return account
    
    def list_accounts(self):
        if not self.accounts:
            print("No accounts available.")
            return
        print("\nList of all accounts:")
        for acc_no, acc in self.accounts.items():
            print(f"A/C No: {acc_no} | Holder: {acc.holder_name} | Balance: {acc.balance} Taka")

    def update_account(self, account):
        self.accounts[account.account_number] = account
        self._save_data()

def main():
    bank = Bank("National Bank")

    while True:
        print("=" * 40)
        print("1. Create New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Cheak Balance")
        print("5. View Transactions")
        print("6. List All Accouts")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            name = input("Enter account holder name: ")
            deposit = float(input("Enter initial deposit amount: "))
            bank.create_account(name, deposit)

        elif choice == "2":
            acc_no = input("Enter 13-digit account number: ")
            account = bank.get_account(acc_no)
            if account:
                amount = float(input("Enter deposit account: "))
                account.deposit(amount)
                bank.update_account(account)

        elif choice == '3':
            acc_no = input("Enter 13-digit account number: ")
            account = bank.get_account(acc_no)
            if account:
                amount = float(input("Enter withdrawl amount: "))
                account.withdraw(amount)
                bank.update_account(account)

        