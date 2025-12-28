def reverse(path):
    myfile = open(path, 'r')
    allines = myfile.readlines()
    myfile.close()
    storage = []
    print(allines)
    for line in allines:
        linestrip = line.strip()
        storage.append(linestrip[::-1] + '\n')
    myfile = open(path, 'w')
    myfile.writelines(storage)
    myfile.close()