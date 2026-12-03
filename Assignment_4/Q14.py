"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 14

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to find the square and cube of a given number.
"""

def square_cube(n):
    return n**2, n**3
number = float(input("Number: "))
print("Square and cube:", square_cube(number))
