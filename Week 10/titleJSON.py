import json
file  = input('Enter the file name:\n')

myfile = open(file)
contents = json.load(myfile)
myfile.close()

print('All the title of books in the JSON file:')

for booktitle in contents:
    print(booktitle["title"])