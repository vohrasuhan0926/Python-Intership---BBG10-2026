# 1. Prices above the average price using list comprehension
prices = [120, 450, 80, 999, 250, 600, 150, 320, 750, 410]
avg_price = sum(prices) / len(prices)
above_avg = [p for p in prices if p > avg_price]
print("1. Average:", avg_price, "| Above average:", above_avg)