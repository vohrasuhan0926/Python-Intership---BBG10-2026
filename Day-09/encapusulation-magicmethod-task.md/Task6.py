#6. Money (__lt__ and __gt__ with Currency Check ).

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __lt__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Cannot compare {self.currency} with {other.currency}")
        return self.amount < other.amount

    def __gt__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Cannot compare {self.currency} with {other.currency}")
        return self.amount > other.amount

# Test
m1 = Money(500, "INR")
m2 = Money(800, "INR")
print("m1 < m2:", m1 < m2)
print("m2 > m1:", m2 > m1)