"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 16

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to find the greatest among three numbers.
"""

def greatest(a, b, c):
    return max(a, b, c)
values = list(map(float, input("Enter three numbers: ").split()))
print("Greatest =", greatest(*values))
