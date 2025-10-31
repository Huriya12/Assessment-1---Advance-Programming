#=========================================================
# Imports
#=========================================================
from tkinter import * # provide tools to build a graphical user interface 
from tkinter import ttk # provide widgets, specifically combobox for this program
from tkinter import simpledialog, messagebox # provide dialog boxes for user input and message boxes for warnings


#=========================================================
# Function to load and access text file
#=========================================================
def loadFile ():
    students = [] # create an empty list to store students' information
    
    with open ("assets/studentMarks.txt", "r") as file_handler: # open text file in read mode
        lines = file_handler.readlines() # read all lines from text file
        
        for line in lines [1:]: # skip first line (number of students)
            line = line.strip() # remove extra spaces and line breaks
            if line == "": # skip empty lines 
                continue
            part = line.strip().split(",") # split each line by commas 
            
            # store student's information details in a dictionary 
            student = {
                "Number": int(part[0]), # student number 
                "Name": part[1], # student name 
                "Coursework": list(map(int, part[2:5])), # student marks 
                "Exam": int(part[5]), # student exam 
            }
            
            students.append(student) # add dictionary to list 
           
        return students # return complete list of students' information 


#==============================================================
# Function to calculate total coursework mark for a student
#============================================================== 
def courseworkTotal(student):
    return sum(student["Coursework"]) # return sum of student's coursework mark 


#==============================================================
# Function to calculate overall percentage mark for a student
#==============================================================
def overallPercentage(student):
    total = courseworkTotal(student) + int(student["Exam"]) # store sum of total coursework mark and exam mark
    return(total / 160) * 100 # return overall percentage mark 


#==================================================================================
# Function to determine a student's grade depending on their overall percentage
#==================================================================================
def grade(grade):
    if grade >= 70: # if a student grade is 70% or higher, the program returns an 'A' grade
        return 'A'
    elif grade >= 60: # else if a student grade is 60% to 69%, the program returns a 'B' grade
        return 'B'
    elif grade >= 50: # else if a student grade is 50% to 59%, the program returns a 'C' grade
        return 'C'
    elif grade >= 40: # else if a student grade is 40% to 49%, the program returns a 'D' grade
        return 'D'
    else: # otherwise, if a student grade is below 40%, the program returns an 'F' grade
        return 'F'


#==================================================================================
# Function to display a student's information detail in a certain order or format
#==================================================================================   
def displayStudent(student):
    return (
        f"Name: {student['Name']}\n" # student name
        f"Number: {student['Number']} \n" # student number 
        f"Coursework Total: {courseworkTotal(student)}\n" # student total coursework mark
        f"Exam Mark: {student['Exam']}\n" # student exam mark
        f"Overall Percentage: {overallPercentage(student):.2f}%\n" # student overall percentage mark
        f"Grade: {grade(overallPercentage(student))}\n\n" # student grade
    )


#===================================================================
# Function to display all students' information and class summary
#===================================================================
def showAll():
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    
    totalPercentage = sum(overallPercentage(student) for student in students) # calculate sum of overall percentages for all students
    averagePercentage = totalPercentage / len(students) # calculate average percentage for the class
    
    # iterate through each student in the list
    for student in students:
        resultBox.insert(END, displayStudent(student)) # display information for each student
        
    resultBox.insert(END, f"Number of Student: {len(students)}\n") # display number of students 
    resultBox.insert(END, f"Average Percentage: {averagePercentage:.2f}%\n") # display average percentage 


#=========================================================
# Function to display student with the highest mark
#=========================================================     
def showHighest():
    highestScore = max(students, key = overallPercentage) # find the student with the highest overall percentage
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    resultBox.insert(END, displayStudent(highestScore)) # display student with the highest mark information


#=========================================================
# Function to display student with the lowest mark
#=========================================================
def showLowest():
    lowestScore = min(students, key = overallPercentage) # find the student with the lowest overall percentage
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    resultBox.insert(END, displayStudent(lowestScore)) # display student with the lowest mark information
    
    
#==============================================================
# Function to view an individual student's information details
#==============================================================
def showIndividual():
    selectedStudent = combobox1.get() # get selected student name from combobox
    
    studentRecord = None # temporarily store the student that matched names with selected student
    
    # iterate through each student in the list to find matching name
    for student in students:
        if student["Name"] == selectedStudent: # if a student matched names with the selected student
            studentRecord = student # store matching student
            break # stop searching
        
    resultBox.delete("1.0", "end") # clear text box before displaying new information
        
    if studentRecord: # if student is found, display selected student information details
        resultBox.insert(END, displayStudent(student))
    else: # otherwise, display an error through a message box
        messagebox.showerror("Error", "Student Not Found.")


#========================================================================
# Function to sort student information in ascending order (by name)
#========================================================================
def sortAscend():
    students.sort(key=lambda student: student["Name"]) # sort student list by key 'Name' in ascending order
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    
    # iterate through each student in the list
    for student in students:
        resultBox.insert(END, displayStudent(student)) # display information for each student


#========================================================================
# Function to sort student information in descending order (by name)
#========================================================================
def sortDescend():
    students.sort(key=lambda student: student["Name"], reverse = True) # sort student list by key 'Name' in descending order
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    
    # iterate through each student in the list
    for student in students:
        resultBox.insert(END, displayStudent(student)) # display information details for each student


#=========================================================
# Function to allow user to add a new student
#=========================================================
def addStudent():
    newNumber = simpledialog.askinteger("Add Student", "Enter Student Number: ") # dialog box popup to ask user to input new student number
    newName = simpledialog.askstring("Add Student", "Enter Student Name: ") # dialog box popup to ask user to input new student name
    newCoursework = simpledialog.askstring("Add Student", "Enter Student Coursework (Note: Separate Marks by Comma ','):") # dialog box popup to ask user to input new student coursework marks
    newExam = simpledialog.askinteger("Add Student", "Enter Student Exam: ") # dialog box popup to ask user to input new student exam mark
    
    # store new student's information details in a dictionary 
    newStudent = {
        "Number" : newNumber, # new student number
        "Name" : newName, # new student name
        "Coursework" : [int(x.strip()) for x in newCoursework.split(",") if x.strip().isdigit()], # convert new coursework marks to integers and split them by commas
        "Exam" : newExam # new student exam mark
    }
    
    students.append(newStudent) # add new student dictionary to list 
    saveFile() # save new student information details to text file
    
    combobox1["values"] = [student["Name"] for student in students] # update combobox options
    resultBox.delete("1.0", "end") # clear text box before displaying new information
    resultBox.insert(END, displayStudent(newStudent)) # display information details for new student


#=========================================================
# Function to allow user to delete a student
#=========================================================
def deleteStudent():
    deleteName = simpledialog.askstring ("Delete Student", "Enter Student Name: ") # dialog box popup to ask user to input the name of the student they wish to delete
    
    # iterate through each student in the list to find matching name
    for student in students:
        if student["Name"].strip().lower() == deleteName.lower(): # if a student's name matches with the user input
            students.remove(student) # remove student from list
            
            saveFile() # save updated student information to text file
            combobox1["values"] = [student["Name"] for student in students] # update combobox options
            resultBox.delete("1.0", "end") # clear text box before displaying new information
            resultBox.insert(END, displayStudent(student)) # display information details for new student


#===================================================================
# Function to allow user to update student's information details
#===================================================================
def updateStudent():
    updateInfo = simpledialog.askstring ("Update Student Info", "Enter Student Name: ") # dialog box popup to ask user to input the name of the student they wish to update
    
    # iterate through each student in the list to find matching name
    for student in students:
        if student["Name"].strip().lower() == updateInfo.lower(): # if a student's name matches with the user input
            updateNumber = simpledialog.askinteger ("Update Student Info", "Enter New Student Number: ") # dialog box popup to ask user to input updated student number
            updateName = simpledialog.askstring ("Update Student Info", "Enter New Student Name: ") # dialog box popup to ask user to input updated student name
            updateCoursework = simpledialog.askstring ("Update Student Info", "Enter New Student Coursework (Note: Separate Marks by Comma ','):") # dialog box popup to ask user to input updated student coursework marks
            updateExam = simpledialog.askinteger ("Update Student Info", "Enter New Student Exam: ") # dialog box popup to ask user to input updated student exam mark
            
            # update student's information details in the list
            student["Number"] = updateNumber # updated student number
            student["Name"] = updateName # updated student name
            student["Coursework"] = [int(x.strip()) for x in updateCoursework.split(",")] # convert updated coursework marks to integers and split them by commas
            student["Exam"] = updateExam # updated student exam mark
            
            saveFile() # save updated student information details to text file
            combobox1["values"] = [student["Name"] for student in students] # update combobox options
            resultBox.delete("1.0", "end") # clear text box before displaying new information
            resultBox.insert(END, displayStudent(student)) # display updated information details for student
            return
        
    messagebox.showerror("Error", "Student Not Found.") # display an error through a message box


#=========================================================
# Function to save all student information to text file
#=========================================================    
def saveFile():
    with open ("assets/studentMarks.txt", "w") as file_handler: # open text file in write mode
        
        # iterate through each student in the list
        for student in students:
            file_handler.write(f"{student["Number"]},{student["Name"]},{','.join(map(str, student["Coursework"]))},{student["Exam"]}\n") # write student's information details in specific order or format


#=========================================================
# The Beginning of the Main Program
#=========================================================

students = loadFile() # call loadFile() function

root = Tk() # create main Tkinter window
root.title("Student Manager") # set main Tkinter window title
root.configure(bg='#faf9e3') # set main Tkinter window background color
root.resizable (False, False) # disable resizing options

label1 = Label (root, # label will appear on the main window
                text = "Student Manager", # text
                font = ("Georgia", 20, "bold"), # font family, size, and weight
                fg='#2e201e', # font color
                bg='#faf9e3' # background color
               )
label1.grid (row = 0, # row number
             column = 0, # column number
             columnspan = 3, # label span across 3 columns
             padx = 5, # horizontal padding
             pady = 15 # vertical padding
            )

button1 = Button (root, # button will appear on the main window
                  text = "View All Students Record", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 5, # button width
                  height = 2, # button height
                  command = showAll, # calls showAll() function when clicked
                 )
button1.grid (row = 1, # row number
              column = 0, # column number
              padx = 5, # horizontal padding
              pady = 6, # vertical padding
              sticky = "ew" # align button to east and west sides of its grid cell
             )

button2 = Button (root, # button will appear on the main window
                  text = "Show Highest Score", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = showHighest # calls showHighest() function when clicked
                 )
button2.grid (row = 1, # row number
              column = 1, # column number
              padx = 5, # horizontal padding
              pady = 6, # vertical padding
              sticky = "ew" # align button to east and west sides of its grid cell
             )

button3 = Button (root, # button will appear on the main window
                  text = "Show Lowest Score", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = showLowest # calls showLowest() function when clicked
                 )
button3.grid (row = 1, # row number
              column = 2, # column number
              padx = 5, # horizontal padding
              pady = 6, # vertical padding
              sticky = "ew" # align button to east and west sides of its grid cell
             )

label2 = Label (root, # label will appear on the main window
                text = "View Individual Student Record: ", # text
                font = ("Georgia", 14, "bold"), # font family, size, and weight
                fg='#30201e', # font color
                bg='#faf9e3' # background color
               )
label2.grid (row = 2, # row number
             column = 0, # column number
             padx = 5, # horizontal padding
             pady = 6 # vertical padding
            )

combobox1 = ttk.Combobox (root, # combobox will appear on the main window
                          font = ("Georgia", 12), # font family and size
                          values = [student['Name'] for student in students] # fill combobox with student names from the list
                         )
combobox1.grid (row = 2, # row number
                column = 1, # column number
                padx = 5, # horizontal padding
                pady = 6, # vertical padding
                sticky = "ew" # align button to east and west sides of its grid cell
               )

button4 = Button (root, # button will appear on the main window
                  text = "View Record", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = showIndividual # calls showIndividual() function when clicked
                 )
button4.grid (row = 2, # row number
              column = 2, # column number
              padx = 5, # horizontal padding
              pady = 6, # vertical padding
              sticky = "ew" # align button to east and west sides of its grid cell
             )

button5 = Button (root, # button will appear on the main window
                  text = "Sort (Ascending Order)", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 5, # button width
                  height = 2, # button height
                  command = sortAscend # calls sortAscend() function when clicked
                 )
button5.grid (row = 3, # row number
              column = 2, # column number
              padx = 5, # horizontal padding
              pady = 5, # vertical padding
              sticky = "new" # align button to north, east, and west sides of its grid cell
             )

button6 = Button (root, # button will appear on the main window
                  text = "Sort (Descending Order)", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = sortDescend # calls sortDescend() function when clicked
                 )
button6.place (x = 581, # x-axis placement
               y = 258, # y-axis placement
              )

button7 = Button (root, # button will appear on the main window
                  text = "Add Student", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = addStudent # calls addStudent() function when clicked
                 )
button7.place (x = 581, # x-axis placement
               y = 320, # y-axis placement
              )

button8 = Button (root, # button will appear on the main window
                  text = "Delete Student", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = deleteStudent # calls deleteStudent() function when clicked
                 )
button8.place (x = 581, # x-axis placement
               y = 383, # y-axis placement
              )

button9 = Button (root, # button will appear on the main window
                  text = "Update Student", # text
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#faf9e3', # background color
                  width = 20, # button width
                  height = 2, # button height
                  command = updateStudent # calls updateStudent() function when clicked
                 )
button9.place (x = 581, # x-axis placement
               y = 446, # y-axis placement
              )

resultBox = Text (root, # text box will appear on the main window
                  font = ("Georgia", 12), # font family and size
                  fg='#2e201e', # font color
                  bg='#f5f3cb', # background color
                  width = 50, # textbox width
                  height = 17, # textbox height
                  )
resultBox.grid (row = 3, # row number
                column = 0, # column number
                columnspan = 2, # text box span across 2 columns
                padx = 5, # horizontal padding
                pady = 5, # vertical padding
                sticky = "new" # align text box to north, east, and west sides of its grid cell
               )

root.mainloop() # keeps Tkinter window open and responsive
            
    