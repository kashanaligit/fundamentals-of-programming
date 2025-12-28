def read_contents(path):
    try:
        myfile = open(path, 'r')
        contents = myfile.read()
        return contents
    except:
        return None