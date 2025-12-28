num = int(input('enter an integer: '))

if num % 2 == 0:
    print('Enter a valid odd number')
    num = int(input('enter an integer: '))

for row in range(1, num // 2 + 2):
    space = (num // 2 + 1 - row)
    print(" " * space + "* " * row)    


for row in range( num // 2, 0, -1):
    space = (num // 2 + 1 - row)
    print(" " * space + "* " * row)          
