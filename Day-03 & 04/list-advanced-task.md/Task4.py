# 4. Transpose of a 3x3 matrix using nested list comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
transpose = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print("4. Transpose Matrix:", transpose)