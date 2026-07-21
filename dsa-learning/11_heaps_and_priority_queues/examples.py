"""
Phase 11: Heaps & Priority Queues - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""
import heapq

print("=== Example 1: MinHeap Implementation from Scratch ===")
class MinHeap:
    def __init__(self):
        self.heap = []
        
    def _parent(self, i):
        return (i - 1) // 2
        
    def _left_child(self, i):
        return 2 * i + 1
        
    def _right_child(self, i):
        return 2 * i + 2
        
    def insert(self, val):
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)
        
    def _sift_up(self, i):
        parent = self._parent(i)
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self._sift_up(parent)
            
    def extract_min(self):
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
            
        min_val = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return min_val
        
    def _sift_down(self, i):
        min_idx = i
        left = self._left_child(i)
        right = self._right_child(i)
        
        if left < len(self.heap) and self.heap[left] < self.heap[min_idx]:
            min_idx = left
        if right < len(self.heap) and self.heap[right] < self.heap[min_idx]:
            min_idx = right
            
        if i != min_idx:
            self.heap[i], self.heap[min_idx] = self.heap[min_idx], self.heap[i]
            self._sift_down(min_idx)
            
    def peek(self):
        return self.heap[0] if self.heap else None

my_heap = MinHeap()
for val in [10, 4, 15, 2, 8]:
    my_heap.insert(val)
    print(f"Inserted {val}, Heap array: {my_heap.heap}")

print(f"Extracted min: {my_heap.extract_min()}, Heap array: {my_heap.heap}")


print("\n=== Example 2: Using Python's heapq Module ===")
# Python's built-in heapq provides min-heap functionality
nums = [40, 10, 20, 50, 30]
print(f"Original list: {nums}")
heapq.heapify(nums) # O(N)
print(f"After heapify: {nums}")

heapq.heappush(nums, 5)
print(f"After pushing 5: {nums}")

smallest = heapq.heappop(nums)
print(f"Popped smallest ({smallest}): {nums}")


print("\n=== Example 3: Heap Sort ===")
def heap_sort(arr):
    # Create a min-heap
    heapq.heapify(arr)
    # Extract elements one by one
    sorted_arr = []
    while arr:
        sorted_arr.append(heapq.heappop(arr))
    return sorted_arr

unsorted = [9, 4, 7, 1, -2, 6, 5]
print(f"Unsorted: {unsorted}")
print(f"Heap sorted: {heap_sort(unsorted)}")


print("\n=== Example 4: Top-K Elements Pattern ===")
def find_k_largest(nums, k):
    # To find K largest elements, we use a Min-Heap of size K.
    # Why? We only keep the K largest seen so far. If a new element
    # is larger than the smallest in our heap (the root), we replace it.
    min_heap = []
    
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    return min_heap

scores = [85, 92, 78, 90, 88, 95, 82]
k = 3
print(f"Scores: {scores}")
print(f"Top {k} scores: {find_k_largest(scores, k)}")


print("\n=== Example 5: Priority Queue Simulation (Task Scheduler) ===")
# Storing tuples in a heap: (priority, item). Heapq uses the first element to sort.
tasks = []
# Priority: 1 is highest, 3 is lowest
heapq.heappush(tasks, (3, "Update documentation"))
heapq.heappush(tasks, (1, "Fix production bug"))
heapq.heappush(tasks, (2, "Review pull requests"))

print("Executing tasks by priority:")
while tasks:
    priority, task_name = heapq.heappop(tasks)
    print(f"Priority {priority}: {task_name}")


print("\n=== Example 6: Two-Heap Median Finder Walkthrough ===")
class MedianFinder:
    def __init__(self):
        # max_heap for the smaller half of numbers (invert values)
        self.small = [] 
        # min_heap for the larger half of numbers
        self.large = []

    def add_num(self, num):
        # Always push to max_heap (small) first
        heapq.heappush(self.small, -num)
        
        # Ensure every element in small is <= every element in large
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
            
        # Balance sizes (small can have at most 1 more element than large)
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2.0

mf = MedianFinder()
stream = [5, 15, 1, 3]
for n in stream:
    mf.add_num(n)
    print(f"Added {n}, current median: {mf.find_median()}")
