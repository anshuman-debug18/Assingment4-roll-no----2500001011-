"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 15

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to check whether a number is even or odd.
"""

def even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"
print(even_odd(int(input("Enter integer: "))))
