"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 33

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function that accepts a list as an argument and returns its largest element.
"""

def largest_item(values):
    return max(values) if values else None
print(largest_item([12, 5, 39, 17]))
