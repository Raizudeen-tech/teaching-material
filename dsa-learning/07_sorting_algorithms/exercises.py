"""
Phase 7: Sorting Algorithms - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# 1. Sort Colors (Dutch National Flag)
# ==========================================
# Link: https://leetcode.com/problems/sort-colors/
# Input: nums = [2,0,2,1,1,0] -> Output: [0,0,1,1,2,2]
# Hint: Use three pointers (low, mid, high) to sort in-place in O(n)
def sort_colors(nums):
    pass

# ==========================================
# 2. Merge Intervals
# ==========================================
# Link: https://leetcode.com/problems/merge-intervals/
# Input: intervals = [[1,3],[2,6],[8,10],[15,18]] -> Output: [[1,6],[8,10],[15,18]]
# Hint: Sort intervals by start time first, then merge overlapping ones.
def merge_intervals(intervals):
    pass

# ==========================================
# 3. Largest Number
# ==========================================
# Link: https://leetcode.com/problems/largest-number/
# Input: nums = [3,30,34,5,9] -> Output: "9534330"
# Hint: Custom sort strings where A and B are compared by A+B vs B+A
def largest_number(nums):
    pass

# ==========================================
# 4. Kth Largest Element in an Array
# ==========================================
# Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
# Input: nums = [3,2,1,5,6,4], k = 2 -> Output: 5
# Hint: Can be done with sorting, but Quickselect or Min-Heap is O(N) average.
def find_kth_largest(nums, k):
    pass

# ==========================================
# 5. Sort List
# ==========================================
# Link: https://leetcode.com/problems/sort-list/
# Input: head = [4,2,1,3] -> Output: [1,2,3,4]
# Hint: Use merge sort on linked lists. Find mid with slow/fast pointers.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def sort_list(head):
    pass

# ==========================================
# 6. Custom: Implement Merge Sort
# ==========================================
# Implement merge sort from scratch returning a sorted array.
# Input: [5, 2, 9, 1, 5, 6] -> Output: [1, 2, 5, 5, 6, 9]
def merge_sort_custom(arr):
    pass

# ==========================================
# 7. Custom: Implement Quick Sort
# ==========================================
# Implement quick sort from scratch mutating the array in-place.
# Input: [5, 2, 9, 1, 5, 6] -> Output: [1, 2, 5, 5, 6, 9]
def quick_sort_custom(arr):
    pass

# ==========================================
# 8. Custom: Sort Students
# ==========================================
# You are given a list of tuples: (name, score, age).
# Sort them by score in descending order. 
# If scores are equal, sort by age in ascending order.
# If ages are equal, sort alphabetically by name.
# Input: [('Rahul', 90, 20), ('Priya', 90, 19), ('Amit', 85, 21)]
# Output: [('Priya', 90, 19), ('Rahul', 90, 20), ('Amit', 85, 21)]
def sort_students(students):
    pass
