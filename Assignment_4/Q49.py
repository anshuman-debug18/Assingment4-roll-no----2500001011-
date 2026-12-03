"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 49

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a user-defined module for student marks calculation and use it in another Python program.
"""

import student_marks
marks = list(map(float, input("Enter marks separated by spaces: ").split()))
print("Total:", student_marks.total(marks))
print("Average:", student_marks.average(marks) if marks else "No marks entered")
