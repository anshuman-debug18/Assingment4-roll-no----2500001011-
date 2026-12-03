"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 38

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the difference between local and global variables having the same name.
"""

value = "Global value"
def demo():
    value = "Local value"
    print("Inside function:", value)
demo()
print("Outside function:", value)
