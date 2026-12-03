"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 50

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a simple user-defined package containing two modules and import functions from both modules.
"""

from student_package.addition import add
from student_package.multiplication import multiply
a, b = map(float, input("Enter two numbers: ").split())
print("Sum:", add(a, b))
print("Product:", multiply(a, b))
