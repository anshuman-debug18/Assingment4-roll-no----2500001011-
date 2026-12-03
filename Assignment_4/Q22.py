"""
PYTHON PROGRAMMING ASSIGNMENT 4 - QUESTION 22

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a function to find the largest element in a list.
"""

def largest(values):
    if not values: raise ValueError("List cannot be empty")
    return max(values)
nums = list(map(float, input("Enter numbers: ").split()))
print("Largest =", largest(nums))
