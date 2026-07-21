"""
Phase 1: Big O Notation & Complexity Analysis - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""
import time
import random

def time_it(func, *args):
    start = time.time()
    func(*args)
    end = time.time()
    return end - start

print("=== Example 1: O(1) Constant Time ===")
# Explanation: No matter how large the list is, getting the first item takes the same amount of time.
def get_first_element(arr):
    return arr[0] if arr else None

arr_small = [1] * 10
arr_large = [1] * 1000000
print(f"Time for small array: {time_it(get_first_element, arr_small):.6f}s")
print(f"Time for large array: {time_it(get_first_element, arr_large):.6f}s")


print("\n=== Example 2: O(n) Linear Time ===")
# Explanation: We must look at each element once. Time scales linearly with input size.
def find_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

print(f"Time for small array: {time_it(find_sum, arr_small):.6f}s")
print(f"Time for large array: {time_it(find_sum, arr_large):.6f}s")


print("\n=== Example 3: O(n²) Quadratic Time ===")
# Explanation: A loop inside a loop. We do n operations, n times.
def print_pairs(arr):
    count = 0
    for i in arr:
        for j in arr:
            count += 1
    return count

arr_n2_small = [1] * 100
arr_n2_med = [1] * 1000
print(f"Time for array size 100: {time_it(print_pairs, arr_n2_small):.6f}s")
print(f"Time for array size 1000: {time_it(print_pairs, arr_n2_med):.6f}s")


print("\n=== Example 4: O(2^n) Exponential Time ===")
# Explanation: Recursive Fibonacci without memoization. Each call branches into two more calls.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(f"Time for fib(10): {time_it(fibonacci, 10):.6f}s")
print(f"Time for fib(30): {time_it(fibonacci, 30):.6f}s")
# Notice how fib(30) takes significantly longer than fib(10). Don't try fib(50) here!
