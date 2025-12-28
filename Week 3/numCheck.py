num = int(input()) #just input() cuz codegrade gives an error
if num == 0:
          print('This is zero, which is an even number')
          
elif num > 0 and num % 2 == 0:
    print('This is a positive even number')
    
elif num > 0 and num % 2 != 0:
    print('This is a positive odd number')
    
elif num < 0 and num % 2 == 0:
    print('This is a negative even number')
    
else:
    print('This is a negative odd number')
     
