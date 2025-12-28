n1 = int(input(''))
n2 = int(input(''))
n3 = int(input(''))

if n1 > n2 and n1 > n3:
    print('Number 1 is the greatest')

elif n2 > n1 and n2 > n3:
    print('Number 2 is the greatest')

elif n3 > n1 and n3 > n2:
    print('Number 3 is the greatest')

else:
    print('All three numbers are equal')
