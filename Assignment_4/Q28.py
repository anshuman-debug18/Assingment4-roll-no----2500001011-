"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 28

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to calculate simple interest using arguments and a return statement.
"""

def simple_interest(principal, rate, time):
    return principal * rate * time / 100
p = float(input("Principal: "))
r = float(input("Rate: "))
t = float(input("Time in years: "))
print("Simple interest =", simple_interest(p, r, t))
