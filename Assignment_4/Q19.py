"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 19

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to check whether a string is a palindrome.
"""

def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]
print(is_palindrome(input("Enter text: ")))
