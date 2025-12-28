# Enter the name of the file:
# example_3.txt
# # The file contains 11 lines.

file_1 = input('Enter the name of the file:\n')
file = open(file_1, 'r')
lines = file.readlines()
lengthoflist = len(lines)
print(lengthoflist)
