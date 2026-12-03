"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 40

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate how local variables behave when two different functions use variables with the same name.
"""

def function_one():
    message = "Local to function_one"
    print(message)
def function_two():
    message = "Local to function_two"
    print(message)
function_one()
function_two()
