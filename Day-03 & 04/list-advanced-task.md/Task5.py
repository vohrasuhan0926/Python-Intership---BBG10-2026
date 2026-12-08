# 5. Sort list of tuples by marks (topper first) using key parameter
students = [("Riya", 88), ("Aman", 95), ("Sara", 72), ("Zoya", 91)]
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print("5. Topper first:", sorted_students)