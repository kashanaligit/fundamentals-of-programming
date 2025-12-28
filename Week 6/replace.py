def integer():
    stringnums = input('Enter a list, separated by commas:\n')
    mylist = (stringnums.split(','))
    list1 = []
    for i in range(len(mylist)):
        num = int(mylist[i])
        if i == 3:
            list1.append(358)
        else:
            list1.append(num)
        
    return list1
unique_numbers = integer()

output = ""
print("Modified list:")
for i in range(len(unique_numbers)):
    if i < len(unique_numbers) - 1:
        output += str(unique_numbers[i]) + ", "
    else:
        output += str(unique_numbers[i])
print(output)
