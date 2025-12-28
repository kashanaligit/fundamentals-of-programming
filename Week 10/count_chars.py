def count_chars(s):
    mydict = {}
    for i in s:
        if i in mydict:
            mydict[i] = mydict[i] + 1
        else:
            mydict[i] = 1
    return mydict            