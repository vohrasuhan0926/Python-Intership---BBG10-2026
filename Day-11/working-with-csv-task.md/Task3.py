
import pandas as pd

df = pd.read_csv("marks.csv")

average = df["Maths"].mean()

print("Average Maths Marks:", average)

topper = df.loc[df["Maths"].idxmax()]

print("Maths Topper:")
print(topper)
