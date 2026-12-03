"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 25

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to find the length of a string without using the len() function.
"""

def string_length(text):
    count = 0
    for _ in text: count += 1
    return count
print("Length =", string_length(input("Enter text: ")))
