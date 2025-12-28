def extract_symmetric(lst):
    conv_set = set(lst)
    new = set()
    for (x,y) in conv_set:
        if (y,x) in conv_set:
            if x < y:
                result = new.add((x,y))

    return new            
