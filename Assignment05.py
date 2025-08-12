# ------------------------------------------------------------------------ #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, \
# and exception handling
# Change Log: (Who, When, What)
# Radha Mehta, 08/11/2025, Creating a code using dictionaries in json \
# handling different types of errors
# ------------------------------------------------------------------------ #

import json

# Define the Data Constants
MENU: str = '''
------ Course Registration Program ------
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
student_first_name: str = ''
student_last_name: str = ''
course_name: str = ''
file = None
menu_choice: str = ''
student_data: dict = {}
students: list[dict[str,str]] = []

# Read the data already available in the Enrollments file
# Handling the file not found error and creating a json file if unavailable
try:
    file = open(FILE_NAME,'r')
    students = json.load(file)
except FileNotFoundError as e:
    print('File not found.')
    print('-- More Information --')
    print(e, e.__doc__, type(e), sep='\n')
    print('Creating a new file since it does not exist...')
    file = open(FILE_NAME, 'w')
    json.dump(students, file)
# Catch All exception
except Exception as e:
    print('Unexpected error')
    print('-- More Information --')
    print(e, e.__doc__, type(e), sep='\n')
# closing the file after all is done
finally:
    if not file.closed:
     file.close()

# Present and Process the data
while (True):

    # Present the menu of choices
    print(MENU)
    menu_choice = input("What would you like to do: ")

    # Input user data
    if menu_choice == "1":
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError('First name must be alphabetic.')
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError('Last name must be alphabetic.')
            course_name = input("Please enter the name of the course: ")
            student_data = {'first_name': student_first_name, 'last_name':\
                student_last_name, 'course': course_name}
            students.append(student_data)
        except ValueError as e:
            print(e)
            print('-- More Information --')
            print(e.__doc__, type(e), sep='\n')
        continue

    # Present the current data
    elif menu_choice == "2":
        print("-" * 50)
        print("The current data is:")
        for student_data in students:
            print(f"{student_data['first_name']},\
{student_data['last_name']},{student_data['course']}")
        print("-" * 50)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        try:
            file= open(FILE_NAME, "w")
            print('This data is being saved to the Enrollments file:')
            for student_data in students:
                print(f"{student_data['first_name']},\
{student_data['last_name']},{student_data['course']}")
            json.dump(students, file)
            file.close()
    # Catch All exception:
        except Exception as e:
            print('Unexpected error')
            print('-- More Information --')
            print(e, e.__doc__, type(e), sep='\n')
        finally:
            if not file.closed:
             file.close()
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

    else:
        print("Please, only choose from options 1-4")

print("Program Ended")