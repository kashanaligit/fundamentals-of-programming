def integer():
    stringnums = input('Enter a list, separated by commas:\n')
    mylist = (stringnums.split(','))
    list1 = []
    for i in range(len(mylist)):
        num = float(mylist[i])
        if i % 2 == 0:
            list1.append(num)
    return list1

unique_numbers = integer()
output = ""
print("Numbers at odd positions:")
for i in range(len(unique_numbers)):
    if i < len(unique_numbers) - 1:
        output += str(unique_numbers[i]) + ", "
    else:
        output += str(unique_numbers[i])
print(output)
