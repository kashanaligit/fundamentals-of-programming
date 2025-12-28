mylist = []
nums = input('Enter a list, separated by commas:\n')
for index in nums.split(', '):
    mylist.append (int(index))
print(f'There are currently {len(mylist)} items in the list. Enter an index number:')

try:
    index = int(input())
    print(f'The item in index {index} is {mylist[index]}.')

except IndexError:
    print(f'Error: Out of the list. There are only {len(mylist)} items in the list.')    
