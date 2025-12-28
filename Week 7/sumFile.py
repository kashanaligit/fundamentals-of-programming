# Product name,Quantity sold,Unit price
# Laptop,5,1200.50
# Monitor,12,250.00
# Keyboard,45,75.99
# Mouse,80,25.00
# # Webcam,10,55.50

inp = input('Enter the name of the CSV file:\n')
file = open(inp, 'r')
lines = file.readlines()
file.close()

mydata = []
revenuefile = open('revenue_report.txt', 'w')

for line in range(1, len(lines)):
    data = lines[line].strip().split(",")
    mydata.append(data)
    
revenuefile.write('Product,Total Revenue\n')    
for i in mydata:
    revenue = float(i[1]) * float(i[2])
    revenuefile.write(f"{i[0]} generated {revenue:.2f} euros in revenue.\n")

print('Revenue has been recorded in the file "revenue_report.txt".')
