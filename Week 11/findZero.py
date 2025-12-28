import numpy as np
rows = int(input('Enter number of rows:\n'))
cols = int(input('Enter number of columns:\n'))
matrix = []
for i in range(rows):
    row_in = input(f'Enter row {i+1}:\n')
    spl = row_in.split()
    temp = []
    for num in spl:
        temp.append(int(num))
    matrix.append(temp)


found = False  
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == 0:
            zero_row = i
            zero_col = j
            found = True
            break  
    if found:
        break  


if found:
    
    for j in range(cols):
        matrix[zero_row][j] = 0

    
    for i in range(rows):
        matrix[i][zero_col] = 0

print("Modified matrix:")
print(np.array(matrix))
        
        

