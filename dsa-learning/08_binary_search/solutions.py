"""
Phase 8: Binary Search - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

import math

# ==========================================
# 1. Binary Search
# ==========================================
# Time Complexity: O(log N)
# Space Complexity: O(1)
def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# ==========================================
# 2. Search Insert Position
# ==========================================
# Time Complexity: O(log N)
# Space Complexity: O(1)
def search_insert(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left

# ==========================================
# 3. Search in Rotated Sorted Array
# ==========================================
# Time Complexity: O(log N)
# Space Complexity: O(1)
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        
        # Check if left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Otherwise right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1

# ==========================================
# 4. Find Minimum in Rotated Sorted Array
# ==========================================
# Time Complexity: O(log N)
# Space Complexity: O(1)
def find_min_rotated(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > nums[right]:
            # Minimum must be in the right half
            left = mid + 1
        else:
            # Minimum could be mid or in the left half
            right = mid
    return nums[left]

# ==========================================
# 5. Koko Eating Bananas
# ==========================================
# Time Complexity: O(N log(Max(P))) where P is piles
# Space Complexity: O(1)
def min_eating_speed(piles, h):
    def can_eat_all(speed):
        hours = 0
        for p in piles:
            hours += math.ceil(p / speed)
        return hours <= h

    left, right = 1, max(piles)
    res = right
    
    while left <= right:
        mid = left + (right - left) // 2
        if can_eat_all(mid):
            res = mid
            right = mid - 1
        else:
            left = mid + 1
    return res

# ==========================================
# 6. Search a 2D Matrix
# ==========================================
# Time Complexity: O(log(M*N))
# Space Complexity: O(1)
def search_matrix(matrix, target):
    if not matrix or not matrix[0]: return False
    
    ROWS, COLS = len(matrix), len(matrix[0])
    left, right = 0, ROWS * COLS - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        row = mid // COLS
        col = mid % COLS
        val = matrix[row][col]
        
        if val == target:
            return True
        elif val < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return False

# ==========================================
# 7. Find Peak Element
# ==========================================
# Time Complexity: O(log N)
# Space Complexity: O(1)
def find_peak_element(nums):
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        # If mid is less than next element, peak must be to the right
        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            # Peak is mid or to the left
            right = mid
            
    return left

# ==========================================
# 8. Median of Two Sorted Arrays
# ==========================================
# Time Complexity: O(log(min(M, N)))
# Space Complexity: O(1)
def find_median_sorted_arrays(nums1, nums2):
    A, B = nums1, nums2
    total = len(nums1) + len(nums2)
    half = total // 2
    
    if len(B) < len(A):
        A, B = B, A
        
    left, right = 0, len(A) - 1
    while True:
        i = (left + right) // 2 # A's pointer
        j = half - i - 2        # B's pointer
        
        Aleft = A[i] if i >= 0 else float("-inf")
        Aright = A[i + 1] if (i + 1) < len(A) else float("inf")
        Bleft = B[j] if j >= 0 else float("-inf")
        Bright = B[j + 1] if (j + 1) < len(B) else float("inf")
        
        # Partition is correct
        if Aleft <= Bright and Bleft <= Aright:
            # Odd
            if total % 2:
                return min(Aright, Bright)
            # Even
            return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
        elif Aleft > Bright:
            right = i - 1
        else:
            left = i + 1
