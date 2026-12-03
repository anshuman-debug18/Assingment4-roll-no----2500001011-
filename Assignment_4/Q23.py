"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 23

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to calculate the average of a list of numbers.
"""

def average(values):
    if not values: raise ValueError("List cannot be empty")
    return sum(values) / len(values)
nums = list(map(float, input("Enter numbers: ").split()))
print("Average =", average(nums))
