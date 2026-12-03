"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 17

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to calculate the factorial of a number.
"""

def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negative integers")
    result = 1
    for i in range(2, n+1): result *= i
    return result
print(factorial(int(input("Enter non-negative integer: "))))
