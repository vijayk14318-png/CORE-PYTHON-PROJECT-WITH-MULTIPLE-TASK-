

# Task 3: Bank Account – Instance Methods
# Scenario: Build a simple bank account system.
# Your Task:
# • Create a BankAccount class with account_number, holder_name and balance.
# • Initialize the values using __init__().
# • Create deposit(amount) to add money.
# • Create withdraw(amount) to subtract money only when sufficient balance is available.
# • Create check_balance() to display the current balance.
# • Test deposit and withdrawal operations.

# print(f"TRansaction History : {bank_account_1.transaction_history}")




class BankAccount :

    def __init__(self,acc_no,holder_name,balance):     # • Create a BankAccount class with account_number, holder_name and balance.


        self.account_number = acc_no
        self.holder_name = holder_name                 # • Initialize the values using __init__().
        self.balance = balance
        self.transaction_history = []                  # print(f"TRansaction History : {bank_account_1.transaction_history}")

    def deposit (self,amt):                            # • Create deposit(amount) to add money.
        if amt > 0:

            self.balance = self.balance + amt
            self.transaction_history.append(f" Deposited amount : {amt}")
            print(f" Deposited amount : {amt}")
            print("====================================================")

    def withdraw (self,amt):                           # • Create withdraw(amount) to subtract money only when sufficient balance is available.
        if self.balance > amt > 0:

            self.balance = self.balance - amt
            self.transaction_history.append(f" Withdrawed amount : {amt}")
            print(f" Withdrawed amount : {amt}")
            print("====================================================")

    def check_balance (self):                          # • Create check_balance() to display the current balance.

        print(f"The final balance : {self.balance}")
        print("====================================================")


bank_account_1 = BankAccount(1002,"VijayKumar Bura",50000)
bank_account_2 = BankAccount(1014,"Sneha Dixit",40000)

bank_account_1.deposit(3000)
bank_account_2.deposit(6000)

bank_account_1.withdraw(1500)
bank_account_2.withdraw(2500)
                                     # • Test deposit and withdrawal operations.
bank_account_1.check_balance()
bank_account_2.check_balance()

print(f"TRansaction History : {bank_account_1.transaction_history}")              # print(f"TRansaction History : {bank_account_1.transaction_history}")
print(f"TRansaction History : {bank_account_2.transaction_history}")