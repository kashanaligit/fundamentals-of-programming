def sum_nums(lst):
    sum1 = 0 
    for index in lst:
        try:
            sum1 += float(index)
            
        except:
            continue
    return sum1        
