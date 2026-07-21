"""
Phase 8: Binary Search - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

import bisect

def classic_binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def find_first_occurrence(arr, target):
    left, right = 0, len(arr) - 1
    result = -1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Keep searching left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result

def find_last_occurrence(arr, target):
    left, right = 0, len(arr) - 1
    result = -1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            result = mid
            left = mid + 1  # Keep searching right
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result

def sqrt_binary_search(x):
    if x < 2: return x
    left, right = 2, x // 2
    while left <= right:
        mid = left + (right - left) // 2
        num = mid * mid
        if num == x:
            return mid
        elif num > x:
            right = mid - 1
        else:
            left = mid + 1
    return right # returns floor(sqrt(x))

print("=== Example 1: Classic Binary Search ===")
arr = [1, 3, 5, 7, 9, 11, 13, 15]
print("Array:", arr)
print("Find 7:", classic_binary_search(arr, 7))
print("Find 8:", classic_binary_search(arr, 8))

print("\n=== Example 2: First & Last Occurrence ===")
dup_arr = [2, 4, 4, 4, 6, 8]
print("Array:", dup_arr)
print("First occurrence of 4:", find_first_occurrence(dup_arr, 4))
print("Last occurrence of 4:", find_last_occurrence(dup_arr, 4))

print("\n=== Example 3: Square Root ===")
print("Sqrt of 16:", sqrt_binary_search(16))
print("Sqrt of 20 (floor):", sqrt_binary_search(20))

print("\n=== Example 4: Python's bisect module ===")
b_arr = [10, 20, 20, 20, 30]
print("Array:", b_arr)
# bisect_left gives index of first occurrence
print("bisect_left(20):", bisect.bisect_left(b_arr, 20))
# bisect_right gives index after the last occurrence
print("bisect_right(20):", bisect.bisect_right(b_arr, 20))
