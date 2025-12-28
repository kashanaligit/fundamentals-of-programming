string_1 = input("Enter a String: ")
p = int(input("Enter a Position For Integer: "))
result = string_1[:p-1] + "@" + string_1[p:]
print(result)        
