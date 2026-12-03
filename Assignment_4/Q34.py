"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 34

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function that accepts a string and returns the number of uppercase and lowercase characters.
"""

def count_case(text):
    return sum(c.isupper() for c in text), sum(c.islower() for c in text)
upper, lower = count_case(input("Enter text: "))
print("Uppercase:", upper, "Lowercase:", lower)
