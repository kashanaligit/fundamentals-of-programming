def flatten(lst):
    mylist = lst
    empty = []
    for i in mylist:
        for j in i:
            empty.append(j)
    return empty
result = flatten([[1,2], [3,4]])
print(result)
            
