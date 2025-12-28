import math

num = int(input("Enter an integer:\n"))

sqr_result = round(math.sqrt(num), 2)
sin_result = round(math.sin(num), 2)
cos_result = round(math.cos(num), 2)

print('The square root of',num,'is',sqr_result)
print('The sin of',num,'is',sin_result)
print('The cos of',num,'is',cos_result)
