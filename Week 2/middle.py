string_1 = input("Enter The First String: ")
string_2 = input("Enter The Second String: ")
middle_string = len(string_1) // 2
result = string_1[:middle_string] + string_2 + string_1[middle_string:]
print("Result:", result) 
