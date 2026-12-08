# 2. apply_discount with default parameter and keyword argument call
def apply_discount(price, percent=10):
    final_price = price - (price * percent / 100)
    return final_price

print("2. Default discount (10%):", apply_discount(1000))
print("   Custom discount (25%):", apply_discount(1000, percent=25))
