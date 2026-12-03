"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 27

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function that accepts three numbers and returns the greatest number.
"""

def greatest_of_three(a, b, c):
    return max(a, b, c)
print(greatest_of_three(*map(float, input("Enter three numbers: ").split())))
