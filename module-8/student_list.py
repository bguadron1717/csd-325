# Name: Brian Guadron
# Date: 11/29/2026
# Assignment Number - Module 8.2 Assignment -
#
# Purpose - The purpose is to develop a Python program that is able to read the student information from a json file, display the original
# student list, add/append a new student, and save the updated list back to the json file
#
# Resource: I use the link on the required materials - Reading & Parsing JSON Data With Python: Tutorial and Python – Append to JSON File  to complete the assignment.
#
# I also used stackoverflow posts to complete the assignment
# stackoverflow url: https://stackoverflow.com/questions/18980039/how-to-append-to-a-json-file-in-python

# Importing the json library
import json

# Opening the student.json file in read mode and storing the student list into my student variable
with open("student.json", "r") as file:
    students = json.load(file)

# created a function that takes a list, loops through the values and formats the list
def display_student_list(student_list):
    for student in student_list:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']} ,"
            f"Email = {student['Email']}")

# Calls the display_student_list to show the list content based on our format
print("\nThe Original Student List: \n")
display_student_list(students)

# Created a new python student using my information
python_student = {
    "F_Name": "Brian",
    "L_Name": "Guadron",
    "Student_ID": 45608,
    "Email": "bgtest@gmail.com"
}

# Added my python student to the end of the student list
students.append(python_student)

# Calls the display_student_list to show the updated list content based on our format
print("\nUpdated the Student List with my student: \n")
display_student_list(students)

# Opening the student.json file in write mode to update the content with my new python user information
with open("student.json", "w") as file:
    json.dump(students, file, indent=4)

# Letting the user know the student file has been updated
print("\nThe student.json file has been updated with the python student \n")

