"""
Phase 2: Arrays & Strings - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

print("=== Example 1: Two Pointers (Reverse Array) ===")
# Explanation: We use left and right pointers and swap elements until they meet.
def reverse_array(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

sample_arr = [1, 2, 3, 4, 5]
print(f"Original: {sample_arr}")
print(f"Reversed: {reverse_array(sample_arr)}")

print("\n=== Example 2: Sliding Window (Max Sum Subarray of Size K) ===")
# Explanation: We slide a window of size K to find the maximum sum efficiently.
def max_subarray_sum(arr, k):
    if not arr or k <= 0 or len(arr) < k:
        return 0
    
    current_sum = sum(arr[:k])
    max_sum = current_sum
    
    for i in range(k, len(arr)):
        current_sum = current_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, current_sum)
        
    return max_sum

arr_sw = [2, 1, 5, 1, 3, 2]
k = 3
print(f"Array: {arr_sw}, K={k}")
print(f"Max sum: {max_subarray_sum(arr_sw, k)}")

print("\n=== Example 3: String Palindrome Check ===")
# Explanation: Two pointers again, but for a string.
def is_palindrome(s):
    # Remove spaces and make lowercase
    s = "".join(char for char in s if char.isalnum()).lower()
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

pal_str = "A man a plan a canal Panama"
print(f"Is '{pal_str}' a palindrome? {is_palindrome(pal_str)}")

print("\n=== Example 4: Prefix Sums ===")
def get_prefix_sums(arr):
    prefix = [0] * len(arr)
    prefix[0] = arr[0]
    for i in range(1, len(arr)):
        prefix[i] = prefix[i-1] + arr[i]
    return prefix

arr_ps = [1, 2, 3, 4]
print(f"Array: {arr_ps}")
print(f"Prefix Sums: {get_prefix_sums(arr_ps)}")
