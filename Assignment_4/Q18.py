"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 18

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to check whether a number is prime.
"""

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True
print(is_prime(int(input("Enter integer: "))))
