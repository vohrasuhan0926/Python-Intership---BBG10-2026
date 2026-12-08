#3. Account, SavingsAccount , and FixedDeposit (Polymorphism in a loop).

class Account:
    def get_interest_rate(self):
        return 4
    
class SavingsAccount(Account):
    def get_interest_rate(self):
        return 6
    
class FixedDeposit(Account):
    def get_interest_rate(self):
        return 7.5
    
# Test
accounts = [Account(), SavingsAccount(), FixedDeposit()]

for acc in accounts:
    print(f"Interest Rate: {acc.get_interest_rate()}")
    
