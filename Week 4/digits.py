numbers = str(number)

smallest_digit = int(numbers[0])
largest_digit = int(numbers[0])

for ch in numbers:
    digit = int(ch)
    if digit < smallest_digit:
        smallest_digit = digit
    if digit > largest_digit:
        largest_digit = digit

print('Smallest digit is', smallest_digit)
print('Largest digit is', largest_digit)
