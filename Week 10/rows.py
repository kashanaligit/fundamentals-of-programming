import csv
def count_complete_rows(path):
    file = open(path)
    readfile = csv.reader(file)

    counter = 0
    first_row = True 
    
    for row in readfile:
        if first_row:
            first_row = False
            continue  # skip header
        
        complete = True
        for cell in row:
            if cell == "":
                complete = False
                break
        if complete:
            counter += 1
    
    file.close()
    return counter   
