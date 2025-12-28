from datetime import datetime

mydate = input('Enter a date in format DD/MM/YYYY:\n')
try:
    req_fmt = datetime.strptime(mydate, '%d/%m/%Y')
    print('The date is valid.')
except ValueError:
    print('Error: The date is invalid.')    

