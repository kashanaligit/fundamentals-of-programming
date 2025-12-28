import csv

def avg_grades(path):
    file = open(path)
    readfile = csv.reader(file)
    grades_dict = {}
    first_row = True 
    
    for row in readfile:
        if first_row:
            first_row = False
            continue

        subject = row[2].strip()
        grade = float(row[3].strip())
        
        if subject not in grades_dict:
            grades_dict[subject] = [grade, 1] 
        else:
            grades_dict[subject][0] += grade   
            grades_dict[subject][1] += 1       
    
    file.close()
    
    avg_dict = {}
    for subject in grades_dict:
        total, count = grades_dict[subject]
        avg_dict[subject] = round(total / count, 2)
    
    return avg_dict
