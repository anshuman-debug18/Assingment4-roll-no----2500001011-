"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 44

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate importing a specific function from a module.
"""

from math import sqrt
number = float(input("Enter a non-negative number: "))
print("Square root =", sqrt(number) if number >= 0 else "Invalid input")
