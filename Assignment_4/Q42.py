"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 42

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a module containing functions for addition, subtraction, multiplication and division.
"""

# This program imports arithmetic_module.py in this folder.
import arithmetic_module
a, b = map(float, input("Enter two numbers: ").split())
print("Addition:", arithmetic_module.add(a, b))
print("Subtraction:", arithmetic_module.subtract(a, b))
print("Multiplication:", arithmetic_module.multiply(a, b))
print("Division:", arithmetic_module.divide(a, b) if b else "Cannot divide by zero")
