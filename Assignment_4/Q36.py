"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 36

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the use of local variables inside a function.
"""

def first():
    local_value = "I exist only inside first()"
    print(local_value)
first()
# print(local_value)  # Would raise NameError outside the function.
