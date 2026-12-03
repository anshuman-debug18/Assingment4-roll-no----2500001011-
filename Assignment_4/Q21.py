"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 21

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to calculate the sum of digits of a number.
"""

def digit_sum(n):
    return sum(int(ch) for ch in str(abs(n)))
print("Sum of digits =", digit_sum(int(input("Enter integer: "))))
