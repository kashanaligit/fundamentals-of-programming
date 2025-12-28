import numpy as np

def create_matrix():
    rows = int(input("Enter number of rows:\n"))
    cols = int(input("Enter number of columns:\n"))
    
    matrix_data = []
    for i in range(rows):
        row_input = input(f"Enter the numbers for row {i+1}:\n")
        row_list = row_input.split()
        row_numbers = []
        for num in row_list:
            row_numbers.append(float(num))
        matrix_data.append(row_numbers)
    
    return np.array(matrix_data, dtype=float)

print("Matrix A:")
A = create_matrix()

print("Matrix B:")
B = create_matrix()

A_square = A.shape[0] == A.shape[1]
B_square = B.shape[0] == B.shape[1]

if not A_square and not B_square:
    print("Both matrices A and B are not square and cannot be inverted.")
elif not A_square:
    print("Matrix A is not square and cannot be inverted.")
elif not B_square:
    print("Matrix B is not square and cannot be inverted.")
else:
    A_inv = np.linalg.inv(A)
    B_inv = np.linalg.inv(B)
    final_result = A_inv @ B_inv
    print("Inverse of matrix A:")
    print(A_inv)
    print("Inverse of matrix B:")
    print(B_inv)
    print("Product of A_inv and B_inv:")
    print(final_result)
