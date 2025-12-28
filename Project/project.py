from datetime import datetime, timedelta
import random

def main_menu():
    print('You may select one of the following:')
    print('1) Add student')
    print('2) Search student')
    print('3) Search course')
    print('4) Add course completion')
    print("5) Show student's record")
    print('0) Exit')



def correct_name(text):
    while True:

        name = input(text).strip()

        if name == "":
            return name
        
        digit_flag = False
        for i in name:
            if i.isdigit():
                digit_flag = True
                break

        if digit_flag:
            print('Entered name cannot contain digits, try again!')
            continue

        if not name[0].isupper():
            print('First letter should be capital, try again!')
            continue
        return name
    


    
def addnewstudent():
    f_name = correct_name('Enter the first name of the student:\n')
    l_name = correct_name('Enter the last name of the student:\n')    
    m_name = correct_name('Enter the middle name of the student (if any), otherwise press enter:')

    studentid = random.randint(10000, 99999)  #1

    email = f"{f_name.lower()}.{l_name.lower()}@lut.fi"   #2

    startyear = str(datetime.now().year)      #3

    degrees = ['CE', 'ET', 'EE', 'ME', 'SE']     #4
    while True:
        st_prog = input('Enter the bachelor program of student:\n')
        if st_prog not in degrees:
            print('Enter valid degree program:\n')
        else:
            break    

    myfile = open('students.txt', 'a')
    myfile.write(f'{studentid},{l_name},{f_name},{m_name},{email},{startyear},{st_prog}\n')
    myfile.close()

    print('Student has been added to the file!\n')




def searchstudent():
    char = input("Enter atleast 3 characters of the student's first, middle or last name:\n")

    if len(char) < 3:
        print('Not enough characters, enter a minimum of 3 characters:\n')
        return
    
    entered_name = char.lower()
    match = False

    myfile = open('students.txt', 'r')
    alllines = myfile.readlines()
    myfile.close()

    for i in alllines:
        i = i.strip()
        if i == '':
            continue

        linesplit = i.split(',')
        if len(linesplit) < 7:         # As there are 7 parts of a student data in the file
            continue   

        studentid = linesplit[0]  
        l_name = linesplit[1]
        f_name = linesplit[2]
        m_name = linesplit[3]

        if entered_name in f_name.lower() or entered_name in l_name.lower() or entered_name in m_name.lower():
            if not match:           # If not false meaning if True then print student found!
                print('Student(s) found.')
                match = True

            print(f'ID: {studentid}, {l_name}, {f_name}') 

    if not match:
        print('No student Found.')  




def searchcourse():
    char = input("Enter atleast 3 characters of the teacher's first, middle or last name:\n")

    if len(char) < 3:
        print('Not enough characters, enter a minimum of 3 characters:\n')
        return
    
    entered_name = char.lower()
    match = False

    myfile = open('courses.txt', 'r')
    alllines = myfile.readlines()
    myfile.close()

    for i in alllines:
        line = i.strip()
        if line == '':
            continue

        linesplit = line.split(',')
        if len(linesplit) < 3:        
            continue 

        courseid = linesplit[0]
        coursename = linesplit[1]
        professor = linesplit[3:]

        if entered_name in coursename.lower():      # Just for comparison
            if not match:
                print('Entry found.')
                match = True   
            print(line)
            continue

        for j in professor:
            if entered_name in j.lower():
                if not match:
                    print('Entry found.')
                    match = True
                print(line)
                break    

    if not match:
        print('No match was found.')



def completecourse():
    found = False
    while not found:
        cour_id = input('Enter the course ID:\n').strip()

        coursesfile = open('courses.txt', 'r')
        for index in coursesfile:
            index = index.strip()
            if len(index) == 0:
                continue

            splitdata = index.split(',')
            if splitdata[0] == cour_id:
                found = True
                break
        coursesfile.close()

        if not found:
            print('Invalid course ID, try again!')

    st_found = False
    while not st_found:
        student_id = input('Enter the student ID:\n').strip()

        studentfile = open('students.txt', 'r')
        for student in studentfile:
            student = student.strip()
            if len(student) == 0:
                continue

            splitdata2 = student.split(',')
            if splitdata2[0] == student_id:
                st_found = True
                break
        studentfile.close()

        if not st_found:
            print('Invalid student ID, try again!')
        
    while True:
        try:
            date = input('Enter the date of completion! (YYYY-MM-DD).\n')
            date_format = datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            print('Invalid date format. Use YYYY-MM-DD. Try again!')
            continue

        datenow = datetime.now()
        monthago = datenow - timedelta(days=30)

        if date_format < monthago:
            print('Input date is older than 30 days. Please contact \"opinto\"')
            continue

        if date_format > datenow:
            print('Input date cannot be in the future.Try again!')
            continue    
        break

    while True:
        grade = input('Enter the grade of student (b/w 1-5):\n')
        if grade.isdigit() and 1 <= int(grade) <= 5:
            grade = int(grade)
            break
        print('Invalid grade! Choose between 1-5')
        
    gradefile = open('passed.txt', 'r')
    passedcontent = gradefile.readlines()
    gradefile.close()

    passedflag = False
    for passedline in range(len(passedcontent)):
        passedivide = passedcontent[passedline].strip().split(',')
        if len(passedivide) < 4:
            continue

        courseidpart = passedivide[0]     # Assigning variables to the respective indexes. 
        studidpart = passedivide[1]
        datepart = passedivide[2]
        gradepart = passedivide[3]

        if courseidpart == cour_id and studidpart == student_id:
            passedflag = True
            if grade > int(gradepart):
                passedcontent[passedline] = f"{cour_id},{student_id},{date},{grade}\n"
            break    

    if not passedflag:
        passedcontent.append(f"{cour_id},{student_id},{date},{grade}\n")

    gradefile = open('passed.txt', 'w')
    gradefile.writelines(passedcontent) 
    gradefile.close()

    print('Record added!')  




def studentrecord():
    studentidinp = input("Enter the student ID:\n").strip()

    
    st_found = False
    st_file = open('students.txt', 'r')
    for index in st_file:
        index = index.strip()
        if len(index) == 0:
            continue
        divide = index.split(',')
        if len(divide) < 7:
            continue

        sid, l_name, f_name, m_name, email, start_year, program = divide
        if sid == studentidinp:
            st_found = True
            break
    st_file.close()

    if not st_found:
        print("Invalid student ID.\n")
        return

    if program == "CE":
        expand = "Computational Engineering"
    elif program == "EE":
        expand = "Electrical Engineering"
    elif program == "ET":
        expand = "Energy Technology"
    elif program == "ME":
        expand = "Mechanical Engineering"
    elif program == "SE":
        expand = "Software Engineering"
    else:
        expand = program

    full_name = l_name + ", " + f_name
    print("\nStudent ID: " + sid)
    print("Name: " + full_name)
    print("Starting year: " + start_year)
    print("Major: " + expand)
    print("Email: " + email)
    print("\nPassed courses:\n")

   
    passedfile = open('passed.txt', 'r')
    passedlines = passedfile.readlines()
    passedfile.close()

    student_courses = []
    for index2 in passedlines:
        index2 = index2.strip()
        if len(index2) == 0:
            continue
        divide2 = index2.split(',')
        if len(divide2) < 4:
            continue
        course_code, sid_passed, date_passed, grade = divide2
        if sid_passed == studentidinp:
            student_courses.append((course_code, date_passed, int(grade)))

    
    coursefile = open('courses.txt', 'r')
    courselines = coursefile.readlines()
    coursefile.close()

    totalcredits = 0
    gradepoints = 0

    for course_code, date_passed, grade in student_courses:
        credit = 0  # reset for each course
        for index3 in courselines:
            index3 = index3.strip()
            if len(index3) == 0:
                continue
            divide3 = index3.split(',')
            if len(divide3) < 3:
                continue

            courid = divide3[0]
            if courid.strip().lower() == course_code.strip().lower():
                course_name = divide3[1]
                credit = int(divide3[2])
                
                teachers = ""
                for t in divide3[3:]:
                    if len(teachers) > 0:
                        teachers += ", "
                    teachers += t
                break

        print("Course ID: " + course_code + ", Name: " + course_name + ", Credits: " + str(credit))
        print("Date: " + date_passed + ", Teacher(s): " + teachers + ", grade: " + str(grade) + "\n")

        totalcredits += credit
        gradepoints += grade

    if len(student_courses) > 0:
        avg_grade = round(gradepoints / len(student_courses), 1)
    else:
        avg_grade = 0

    print("Total credits: " + str(totalcredits) + ", average grade: " + str(avg_grade) + "\n")



while True:
    main_menu()
    user_choice = input('Enter your preference:\n').strip()

    if user_choice.isdigit():
        user_choice = int(user_choice)

    else:
        print('Given prefernce doesnt exist, give a valid input.\n')    

    if user_choice == 1:
        addnewstudent()

    elif user_choice == 2:
        searchstudent()

    elif user_choice == 3:
        searchcourse()

    elif user_choice == 4:
        completecourse()  

    elif user_choice == 5:
        studentrecord()      
        
    elif user_choice == 0:
        print('Bye! Exiting the program.')
        break
    else:
        print('Given prefernce doesnt exist, give a valid input.\n')        










