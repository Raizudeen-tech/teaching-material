"""
Phase 7: Sorting Algorithms - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

from functools import cmp_to_key
import heapq

# ==========================================
# 1. Sort Colors (Dutch National Flag)
# ==========================================
# Time Complexity: O(N)
# Space Complexity: O(1)
def sort_colors(nums):
    low, mid, high = 0, 0, len(nums) - 1
    
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

# ==========================================
# 2. Merge Intervals
# ==========================================
# Time Complexity: O(N log N)
# Space Complexity: O(N) for output
def merge_intervals(intervals):
    if not intervals:
        return []
    
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        
        if current[0] <= last[1]:
            # Overlapping intervals, update the end if needed
            last[1] = max(last[1], current[1])
        else:
            # Non-overlapping interval, append to list
            merged.append(current)
            
    return merged

# ==========================================
# 3. Largest Number
# ==========================================
# Time Complexity: O(N log N * L) where L is max length of string
# Space Complexity: O(N)
def largest_number(nums):
    # Convert all integers to strings
    nums_str = [str(n) for n in nums]
    
    # Custom comparator
    def compare(n1, n2):
        if n1 + n2 > n2 + n1:
            return -1
        elif n1 + n2 < n2 + n1:
            return 1
        else:
            return 0
            
    nums_str.sort(key=cmp_to_key(compare))
    
    # Join and handle edge case of multiple zeros
    return str(int("".join(nums_str)))

# ==========================================
# 4. Kth Largest Element in an Array
# ==========================================
# Time Complexity: O(N log K) using Min-Heap
# Space Complexity: O(K)
def find_kth_largest(nums, k):
    # Min heap of size k
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    return min_heap[0]

# ==========================================
# 5. Sort List
# ==========================================
# Time Complexity: O(N log N)
# Space Complexity: O(log N) due to recursion stack
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def sort_list(head):
    if not head or not head.next:
        return head
    
    # Split the list into two halves
    def get_mid(head):
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    
    def merge(list1, list2):
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next

    mid = get_mid(head)
    right = mid.next
    mid.next = None
    
    left = sort_list(head)
    right = sort_list(right)
    
    return merge(left, right)

# ==========================================
# 6. Custom: Implement Merge Sort
# ==========================================
# Time Complexity: O(N log N)
# Space Complexity: O(N)
def merge_sort_custom(arr):
    if len(arr) <= 1:
        return arr
        
    mid = len(arr) // 2
    left = merge_sort_custom(arr[:mid])
    right = merge_sort_custom(arr[mid:])
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ==========================================
# 7. Custom: Implement Quick Sort
# ==========================================
# Time Complexity: O(N log N) average, O(N^2) worst
# Space Complexity: O(log N)
def quick_sort_custom(arr):
    def _quick_sort(items, low, high):
        if low < high:
            pi = partition(items, low, high)
            _quick_sort(items, low, pi - 1)
            _quick_sort(items, pi + 1, high)

    def partition(items, low, high):
        pivot = items[high]
        i = low - 1
        for j in range(low, high):
            if items[j] <= pivot:
                i = i + 1
                items[i], items[j] = items[j], items[i]
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1

    _quick_sort(arr, 0, len(arr) - 1)
    return arr

# ==========================================
# 8. Custom: Sort Students
# ==========================================
# Time Complexity: O(N log N)
# Space Complexity: O(N) for Timsort
def sort_students(students):
    # Sort by score(desc), age(asc), name(asc)
    return sorted(students, key=lambda x: (-x[1], x[2], x[0]))
