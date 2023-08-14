# Topic: Nested Lists and 2D Matrices

matrix = [[1, 2, 3], [4, 5, 6]]
flat = [val for row in matrix for val in row]
print(matrix[1][2], flat)

# Logic:
# 2D grids are represented as lists of lists and accessed with [row][col] indices.
