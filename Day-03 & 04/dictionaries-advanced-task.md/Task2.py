# 2. Find student with highest marks without using max() directly
students = [
    {"name": "Riya", "marks": 88},
    {"name": "Aman", "marks": 95},
    {"name": "Sara", "marks": 79},
    {"name": "Kabir", "marks": 91}
]
topper = students[0]
for s in students:
    if s["marks"] > topper["marks"]:
        topper = s
print(f"2. Topper: {topper['name']} with {topper['marks']} marks")