"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 20

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to reverse a given string.
"""

def reverse_string(text):
    result = ""
    for ch in text: result = ch + result
    return result
print(reverse_string(input("Enter text: ")))
