"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 10

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the use of ceil(), floor() and sqrt() functions.
"""

import math
n = float(input("Enter a positive number: "))
if n >= 0: print("ceil:", math.ceil(n), "floor:", math.floor(n), "sqrt:", math.sqrt(n))
else: print("Square root requires a non-negative number.")
