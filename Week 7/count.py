def count(path):
    myfile = open(path, 'r')
    allines = myfile.readlines()
    myfile.close()

    chars = []
    words = []

    for line in allines:
        chars += [*line]
        words += line.split()
    return[len(chars), len(words)]    

