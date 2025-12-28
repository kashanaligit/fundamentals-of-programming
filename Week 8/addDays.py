from datetime import datetime, timedelta

input_date = input('Enter a date:\n') #cannot use int cuz '.'are used so it gives an error
add_day = int(input('Enter a number of days:\n'))

date_obj = datetime.strptime(input_date,'%d.%m.%Y')
daysadded = timedelta(days = add_day)

new_date_demo = date_obj + daysadded
new_date = new_date_demo.strftime('%d.%m.%Y')

print('The new date is:',new_date)
