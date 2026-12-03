"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 43

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to import the math module and calculate the square root and factorial of a number.
"""

import math
n = int(input("Enter a non-negative integer: "))
if n >= 0: print("Square root:", math.sqrt(n), "Factorial:", math.factorial(n))
else: print("Enter a non-negative integer.")
