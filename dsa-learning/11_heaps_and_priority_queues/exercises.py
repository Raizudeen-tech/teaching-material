"""
Phase 11: Heaps & Priority Queues - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""
import heapq

# ==========================================
# Exercise 1: Kth Largest Element in a Stream
# Difficulty: ⭐
# Link: https://leetcode.com/problems/kth-largest-element-in-a-stream/
#
# Design a class to find the kth largest element in a stream.
# Note that it is the kth largest element in the sorted order, not the kth distinct element.
# ==========================================
# Hint: Use a min-heap of size k to keep track of the k largest elements seen so far.
class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        pass

    def add(self, val: int) -> int:
        pass


# ==========================================
# Exercise 2: Last Stone Weight
# Difficulty: ⭐
# Link: https://leetcode.com/problems/last-stone-weight/
#
# You are given an array of integers stones where stones[i] is the weight of the ith stone.
# We play a game with the stones. On each turn, we choose the heaviest two stones and smash them together.
# Suppose the heaviest two stones have weights x and y with x <= y. The result of this smash is:
# - If x == y, both stones are destroyed.
# - If x != y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.
# Return the weight of the last remaining stone. If there are no stones left, return 0.
# ==========================================
# Hint: Python's heapq is a min-heap. How can you use it as a max-heap?
def lastStoneWeight(stones: list[int]) -> int:
    pass


# ==========================================
# Exercise 3: K Closest Points to Origin
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/k-closest-points-to-origin/
#
# Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane and an integer k, 
# return the k closest points to the origin (0, 0).
# The distance between two points on the X-Y plane is the Euclidean distance (i.e., sqrt(x^2 + y^2)).
# ==========================================
# Hint: You can push tuples like (distance, point) into the heap. Use a max-heap of size K.
def kClosest(points: list[list[int]], k: int) -> list[list[int]]:
    pass


# ==========================================
# Exercise 4: Task Scheduler
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/task-scheduler/
#
# Given a characters array tasks, representing the tasks a CPU needs to do, and a non-negative integer n 
# that represents the cooldown period between two same tasks.
# Return the least number of units of times that the CPU will take to finish all the given tasks.
# ==========================================
# Hint: Count task frequencies, use a max-heap to process the most frequent tasks first, and a queue for cooldowns.
def leastInterval(tasks: list[str], n: int) -> int:
    pass


# ==========================================
# Exercise 5: Kth Largest Element in an Array
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
#
# Given an integer array nums and an integer k, return the kth largest element in the array.
# Can you solve it without sorting?
# ==========================================
# Hint: Use a min-heap of size K.
def findKthLargest(nums: list[int], k: int) -> int:
    pass


# ==========================================
# Exercise 6: Find Median from Data Stream
# Difficulty: ⭐⭐⭐
# Link: https://leetcode.com/problems/find-median-from-data-stream/
#
# The median is the middle value in an ordered integer list. If the size of the list is even, 
# there is no middle value, and the median is the mean of the two middle values.
# Implement the MedianFinder class.
# ==========================================
def class_MedianFinder():
    class MedianFinder:
        def __init__(self):
            pass

        def addNum(self, num: int) -> None:
            pass

        def findMedian(self) -> float:
            pass
    return MedianFinder


# ==========================================
# Exercise 7: Implement a MinHeap class from scratch
# Difficulty: ⭐⭐
# Custom problem
#
# Implement `push` and `pop` methods for a MinHeap.
# ==========================================
class CustomMinHeap:
    def __init__(self):
        self.heap = []
        
    def push(self, val: int):
        pass
        
    def pop(self) -> int:
        pass


# ==========================================
# Exercise 8: Merge K sorted lists using heap
# Difficulty: ⭐⭐
# Custom problem
#
# Given K sorted lists of integers, merge them into one sorted list using a heap.
# ==========================================
def merge_k_lists(lists: list[list[int]]) -> list[int]:
    pass


if __name__ == "__main__":
    print("Testing Exercise 1...")
    obj = KthLargest(3, [4, 5, 8, 2])
    assert obj.add(3) == 4
    assert obj.add(5) == 5
    print("Exercise 1 passed!")

    print("Testing Exercise 2...")
    assert lastStoneWeight([2,7,4,1,8,1]) == 1
    print("Exercise 2 passed!")
    
    # Add your own tests for the remaining exercises!
    print("All provided tests passed!")
