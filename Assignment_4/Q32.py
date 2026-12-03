"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 32

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to demonstrate variable-length arguments using *args.
"""

def total(*args):
    return sum(args)
print("Total =", total(10, 20, 30, 40))
