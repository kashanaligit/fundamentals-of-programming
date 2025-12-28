from datetime import datetime, timedelta
def next_standup_dates( start_date, n ):
    currentdate =  datetime.strptime(start_date,'%d.%m.%Y')

    my_list = []
    while len(my_list) < n:
        if currentdate.weekday() < 5:
            my_list.append(currentdate.strftime('%d.%m.%Y'))
        currentdate =  currentdate + timedelta(days=1)
    return my_list