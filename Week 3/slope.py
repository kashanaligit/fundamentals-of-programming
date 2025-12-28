x1 = float(input(''))
x2 = float(input(''))
y1 = float(input(''))
y2 = float(input(''))

if x1 == x2:
    print('vertical line')

else:
    m = (y2 - y1) / (x2 - x1)

    if m > 0:
        print('positive slope')
        
    elif m < 0:
         print('negative slope')
    
    else:
        print('horizontal line')
