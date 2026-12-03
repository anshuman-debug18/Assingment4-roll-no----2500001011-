"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 39

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to modify a global variable inside a function using the global keyword.
"""

counter = 0
def update():
    global counter
    counter += 1
update()
print("Updated global counter:", counter)
