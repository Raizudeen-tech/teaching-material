"""
Phase 1: Big O Notation & Complexity Analysis - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# Exercise 1: Identify Time Complexity ⭐
# What is the time complexity of this function?
# Write your answer as a string return value.
def complexity_one():
    # Code snippet:
    # def func(arr):
    #     for i in range(len(arr)):
    #         print(arr[i])
    #     for j in range(len(arr)):
    #         print(arr[j])
    pass

# Exercise 2: Identify Time Complexity ⭐
# What is the time complexity of this function?
def complexity_two():
    # Code snippet:
    # def func(n):
    #     while n > 1:
    #         n = n // 2
    pass

# Exercise 3: Identify Time Complexity ⭐⭐
# What is the time complexity of this function?
def complexity_three():
    # Code snippet:
    # def func(matrix):
    #     for row in matrix:
    #         for col in row:
    #             if col == 0:
    #                 return True
    #     return False
    pass

# Exercise 4: Constant Space ⭐⭐
# Write a function that takes a list of numbers and returns their average.
# Requirement: It must run in O(n) Time and O(1) Space.
def calculate_average(nums):
    pass

# Exercise 5: Optimize a Brute Force Solution ⭐⭐⭐
# You are given a list of names. Find if there are any duplicate names.
# The below solution is O(n^2). Optimize it to O(n) Time and O(n) Space.
def has_duplicates_brute_force(names):
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if names[i] == names[j]:
                return True
    return False

def has_duplicates_optimized(names):
    pass

# Test cases
if __name__ == "__main__":
    print("Run solutions.py to check answers, or write your own tests here!")
