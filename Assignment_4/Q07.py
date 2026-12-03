"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 07

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the factorial of a number using the math module.
"""

import math
n = int(input("Enter a non-negative integer: "))
print("Factorial =", math.factorial(n) if n >= 0 else "Invalid input")
