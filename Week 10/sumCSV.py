import csv
inp = input('Enter the file name:\n')
file = open(inp)

content = csv.DictReader(file)
sum_result = 0

for row in content:
    keys = list(row.keys())     
    second_col_key = keys[1]
    sum_result += float(row[second_col_key])

file.close()
sum_result = round(sum_result, 2)
print("The sum of all numbers in the second column is:", sum_result)    
