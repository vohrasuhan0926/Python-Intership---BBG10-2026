# 1. Function returning (lowest, highest, average) tuple and unpacking it
def analyze_marks(marks):
    lowest = min(marks)
    highest = max(marks)
    average = round(sum(marks) / len(marks), 2)
    return (lowest, highest, average)

student_marks = [78, 92, 65, 88, 95, 71]
low, high, avg = analyze_marks(student_marks)
print(f"1. Lowest: {low}, Highest: {high}, Average: {avg}")
