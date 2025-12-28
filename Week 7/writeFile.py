file = input("Enter a text file's name:\n")
myfile = open(file, 'w')
content = myfile.write('Land of The Curious')
myfile.close()