from datetime import datetime
today = datetime.now()
newformat = today.strftime('%d-%m-%Y %H:%M')
print(newformat)
