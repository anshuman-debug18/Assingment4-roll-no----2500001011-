"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 24

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to count vowels in a given string.
"""

def count_vowels(text):
    return sum(ch.lower() in "aeiou" for ch in text)
print("Vowels =", count_vowels(input("Enter text: ")))
