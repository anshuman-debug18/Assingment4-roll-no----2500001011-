"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 26

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function that accepts two arguments and returns their product.
"""

def product(a, b):
    return a * b
x, y = map(float, input("Enter two numbers: ").split())
print("Product =", product(x, y))
