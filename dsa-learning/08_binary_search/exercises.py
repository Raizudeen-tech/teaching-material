"""
Phase 8: Binary Search - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# 1. Binary Search
# ==========================================
# Link: https://leetcode.com/problems/binary-search/
# Input: nums = [-1,0,3,5,9,12], target = 9 -> Output: 4
# Hint: Classic template
def search(nums, target):
    pass

# ==========================================
# 2. Search Insert Position
# ==========================================
# Link: https://leetcode.com/problems/search-insert-position/
# Input: nums = [1,3,5,6], target = 5 -> Output: 2
# Hint: If target not found, left pointer will be at the correct insertion index.
def search_insert(nums, target):
    pass

# ==========================================
# 3. Search in Rotated Sorted Array
# ==========================================
# Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
# Input: nums = [4,5,6,7,0,1,2], target = 0 -> Output: 4
# Hint: Figure out which half (left to mid, or mid to right) is perfectly sorted.
def search_rotated(nums, target):
    pass

# ==========================================
# 4. Find Minimum in Rotated Sorted Array
# ==========================================
# Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# Input: nums = [3,4,5,1,2] -> Output: 1
# Hint: Compare mid with the rightmost element.
def find_min_rotated(nums):
    pass

# ==========================================
# 5. Koko Eating Bananas
# ==========================================
# Link: https://leetcode.com/problems/koko-eating-bananas/
# Input: piles = [3,6,7,11], h = 8 -> Output: 4
# Hint: Binary search on the answer space [1, max(piles)].
def min_eating_speed(piles, h):
    pass

# ==========================================
# 6. Search a 2D Matrix
# ==========================================
# Link: https://leetcode.com/problems/search-a-2d-matrix/
# Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3 -> Output: True
# Hint: Treat the 2D matrix as a 1D array.
def search_matrix(matrix, target):
    pass

# ==========================================
# 7. Find Peak Element
# ==========================================
# Link: https://leetcode.com/problems/find-peak-element/
# Input: nums = [1,2,3,1] -> Output: 2
# Hint: If mid < mid+1, the peak must be to the right!
def find_peak_element(nums):
    pass

# ==========================================
# 8. Median of Two Sorted Arrays
# ==========================================
# Link: https://leetcode.com/problems/median-of-two-sorted-arrays/
# Input: nums1 = [1,3], nums2 = [2] -> Output: 2.00000
# Hint: Binary search the smaller array to find a partition point where 
# left_max <= right_min for both arrays.
def find_median_sorted_arrays(nums1, nums2):
    pass
