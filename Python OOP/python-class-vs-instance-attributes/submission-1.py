class BankAccount: 
    total_accounts = 0 #total accounts in the WHOLE bank
    total_balance = 0 #totals balance in the WHOLE bank
    # TODO: Add class and instance attributes at their appropriate places
    
    def __init__(self, name: str, balance: float):
        self.name = name
        self.balance = balance
        BankAccount.total_balance += balance
        BankAccount.total_accounts += 1 
        #since a new account was created, the whole bank has now one new account
        #since balance was deposited into this account, the bank now has a increased total balance of onwership of these accounts 

# TODO: Create two accounts

#Create two accounts, "Alice" and "Bob" with balances 1000 and 2000 respectively
alice_account = BankAccount("Alice", 1000) 

bob_account = BankAccount("Bob", 2000)

# TODO: Print the information using the mentioned format

print(f"Alice's balance: ${alice_account.balance}")

print(f"Bob's balance: ${bob_account.balance}")

print(f"Total Accounts: {BankAccount.total_accounts}")

print(f"Total Balance: ${BankAccount.total_balance}")