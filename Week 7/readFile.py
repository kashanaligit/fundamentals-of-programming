# Enter the name of the file:
# example_1.txt
# The content of the file is: "This is a new chapter."


newfile = input('Enter the name of the file:\n')
file = open(newfile, "r")
info = file.read()
file.close()
print(info)
