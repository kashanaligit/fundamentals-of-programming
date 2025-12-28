def isarmstrong(num):
    L = len(str(num))
    sum = 0
    for i in str(num):
        sum = sum + int(i) ** L
    if sum == num:
        return True
    else:
        return False

print(isarmstrong(15))    
        
        
    
