def sum_num_file(path):
    myfile = open(path, 'r')
    allines = myfile.readlines()
    myfile.close()

    result = 0
    for line in allines:
        numberstrip = float(line.strip())
        result += numberstrip
    return round(result, 3)