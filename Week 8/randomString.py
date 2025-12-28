import random
import string

low_ch = int(input('Enter a number of lowercase characters:\n'))
up_ch = int(input('Enter a number of uppercase characters:\n'))
di_ch = int(input('Enter a number of digit characters:\n'))

lower = random.choices(string.ascii_lowercase, k = low_ch)
upper = random.choices(string.ascii_uppercase, k = up_ch)
digit = random.choices(string.digits, k = di_ch)

all_ch = lower + upper + digit

str_result = ''
for ch in all_ch:
    str_result += ch

print('Your random string is',str_result)
