"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 41

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.
"""

# This program imports the companion module square_module.py in this folder.
import square_module
number = float(input("Enter a number: "))
print("Square =", square_module.square(number))
