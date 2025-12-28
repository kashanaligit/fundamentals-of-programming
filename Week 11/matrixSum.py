rows = int(input("Enter number of rows:\n"))
cols = int(input("Enter number of columns:\n"))

matrix = []

for i in range(rows):
    row_input = input(f"Enter the numbers for row {i + 1}:\n")
    row_numbers = []
    
    parts = row_input.split()
    for x in parts:
        row_numbers.append(int(x))
    
    matrix.append(row_numbers)

sum_rows = []
for row in matrix:
    total = 0
    for num in row:
        total += num
    sum_rows.append(total)

sum_columns = []
for c in range(cols):
    col_total = 0
    for r in range(rows):
        col_total += matrix[r][c]
    sum_columns.append(col_total)

total_sum = 0
for row in matrix:
    for num in row:
        total_sum += num

print("Row sums:", sum_rows)
print("Column sums:", sum_columns)
print("Total sum:", total_sum)
