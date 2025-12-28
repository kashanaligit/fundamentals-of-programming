def input_num():
    try:
        num = float(input(''))
        return num
    except:
        print('Wrong input. The input should be a number only.')
        return None
       
new_num = int(input('How many numbers that you want to input:\n'))

sum = 0
count = 0

while count < new_num:
    print(f'{new_num - count} number(s) left to input. Enter a number:')
    num = input_num()

    if num is not None:
        sum += num
        count += 1

print(f'The sum of {new_num} input numbers is {round(sum, 2)}')        
