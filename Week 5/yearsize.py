def yearsize(num):
    if num % 400 == 0:
        return 366
    elif num % 100 == 0:
        return 365
    elif num % 4 == 0:
        return 366
    else:
        return 365

print(yearsize(1900))    
