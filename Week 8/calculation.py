import math

radius = float(input('Enter a float number for the radius:\n'))

cir_result = round(2 * math.pi *radius, 3)
area_result = round(math.pi * radius**2, 3)

print('The circumference is:',cir_result)
print('The area is:',area_result)
