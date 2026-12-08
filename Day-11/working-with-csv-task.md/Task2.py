
import pandas as pd

df = pd.read_csv("products.csv")

result = df[df["Price"] > 5000]

print("Products with Price Greater than 5000:")
print(result)
