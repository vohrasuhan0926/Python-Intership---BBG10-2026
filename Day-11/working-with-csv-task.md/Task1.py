
import pandas as pd

df = pd.read_csv("products.csv")

print("First 2 Rows:")
print(df.head(2))

print("Total Dimensions:")
print(df.shape)
