"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 09

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the value of sine, cosine and tangent for a given angle.
"""

import math
degrees = float(input("Enter angle in degrees: "))
radians = math.radians(degrees)
print("Sine:", math.sin(radians))
print("Cosine:", math.cos(radians))
print("Tangent:", math.tan(radians))
