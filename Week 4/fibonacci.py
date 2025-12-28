print('Enter how many Fibonacci numbers to print:')

n = int(input(''))
if n <= 0:
    print('You entered an invalid number.')

else:
    first_num = 0
    second_num = 1
    
for num in range(n):
    print(first_num)
    random_num = first_num + second_num
    first_num = second_num
    second_num = random_num
        
