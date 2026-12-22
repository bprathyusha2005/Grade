# class BankAccount:
#     def __init__(self, acc_no, name, balance):
#         self.acc_no=acc_no
#         self.name=name
#         self.balance=balance
#     def deposit(self,amount):
#         if amount>0:
#             self.balance+=amount
#             print("deposited",amount)
#         else:
#             print("invalid amount")
#     def withdraw(self,amount):
#         if amount>0 and amount<=self.balance:
#             self.balance-=amount
#             print("withdraw successful",amount)
#         else:
#             print("insufficient balance")
#     def transfer(self,receiver,amount):
#         if amount>0 and amount<=self.balance:
#             self.balance-=amount
#             self.receiver+=amount
#             print("transferred amount",amount)
#         else:
#             print("transfer failed")
#     def display(self):
#         print("acc_no",self.acc_no)
#         print("name",self.name)
#         print("balance",self.balance)
# a1=BankAccount("101","sita",1500)
# a2=BankAccount("102","manee",2000)
# a1.deposit(500)
# a1.withdraw(200)                                                
# a1.transfer(a2,30)
# a1.display()
# a2.display()



# from typing import Literal
# class BankError(Exception):
#     pass
# class InsufficientBalance(BankError):
#     pass
# class filenotfound(BankError):
#     pass
# class Account(account_id:str,owner:str,balance)











from typing import Literal

class BankError(Exception):
    pass


class InsufficientBalance(BankError):
    pass


class AccountNotFoundError(BankError):
    pass


class Account:
    def _init_(self, account_id: str, owner: str, balance: int):
        self.account_id = account_id
        self.owner = owner
        self.balance = balance
        self.hisory = []

    def deposit(self, amount: int):
        if amount <= 0:
            raise ValueError("Amount should be positive")
        self.balance += amount
        self.hisory.append(f"Amount deposited: {amount}")

    def withdrawl(self, amount: int):
        if amount <= 0:
            raise ValueError("Amount should be positive")

        if amount >= self.balance:
            raise InsufficientBalance("Insufficient balance")

        self.balance -= amount
        self.hisory.append(f"Amount withdrawn: {amount}")


class SavingAccount(Account):
    def _int_(self, account_id: str, owner: str, balance: int, min_balance=1000):
        super()._init_(account_id, owner, balance)
        self.min_balance = min_balance

    def can_withdraw(self, amount: int):
        result = self.balance - amount
        return result >= self.min_balance

    def apply_intrest(self, rate: int):
        intrest = round(self.balance * rate, 2)
        self.balance += intrest
        return intrest


class Bank:
    def _init_(self):
        self.accounts = {}

    def open_acount(self, account: Literal[Account, SavingAccount]):
        self.accounts[account.account_id] = account

    def get(self, account_id: int):
        if account_id not in self.accounts:
            raise AccountNotFoundError("Account not found")
        return self.accounts[account_id]

    def transfer(self, from_id: str, to_id: str, amount: int):
        if amount <= 0:
            raise ValueError("Amount should be positive")

        sender = self.get(from_id)
        receiver = self.get(to_id)

        sender.withdraw(amount)
        receiver.deposit(amount)

    def total_deposits(self):
        return sum(account.balance for account in self.accounts.values())


bank = Bank()
bank.open_acount(Account("p1", "Prathyusha", 0))
bank.open_acount(SavingAccount("p2", "Manesha", 10))
bank.transfer("p1", "p2", 100)

print(bank.get("p1").balance)














