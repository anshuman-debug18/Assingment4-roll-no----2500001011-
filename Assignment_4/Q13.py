"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 13

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to calculate the area of a circle.
"""

import math
def circle_area(radius):
    return math.pi * radius ** 2
r = float(input("Radius: "))
print("Area =", circle_area(r))
