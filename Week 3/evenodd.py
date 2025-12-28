num = int(input('Enter an Integer: '))

evenodd = 'even' * (num % 2 == 0) + 'odd' * (num % 2 == 1)

print('The number ' + str(num) + ' is ' + evenodd)          
          
