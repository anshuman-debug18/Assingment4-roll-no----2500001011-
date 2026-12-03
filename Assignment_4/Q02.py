"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 02

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the maximum and minimum values from a given collection using built-in functions.
"""

values = [float(x) for x in input("Enter numbers: ").split()]
if values: print("Maximum:", max(values), "Minimum:", min(values))
else: print("No values entered.")
