"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 46

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate importing a module using an alias.
"""

import math as m
n = float(input("Enter number: "))
print("Square root =", m.sqrt(n) if n >= 0 else "Invalid input")
