"""
Phase 11: Heaps & Priority Queues - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""
import heapq
from collections import Counter, deque

# ==========================================
# Exercise 1: Kth Largest Element in a Stream
# ==========================================
# Time Complexity: O(N log K) for init, O(log K) for add
# Space Complexity: O(K) for the heap
class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.min_heap = nums
        heapq.heapify(self.min_heap)
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.min_heap, val)
        if len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)
        return self.min_heap[0]


# ==========================================
# Exercise 2: Last Stone Weight
# ==========================================
# Time Complexity: O(N log N)
# Space Complexity: O(N) to store the heap
def lastStoneWeight(stones: list[int]) -> int:
    # Python has min-heap, so we negate weights to simulate max-heap
    max_heap = [-s for s in stones]
    heapq.heapify(max_heap)
    
    while len(max_heap) > 1:
        y = -heapq.heappop(max_heap)
        x = -heapq.heappop(max_heap)
        if x != y:
            heapq.heappush(max_heap, -(y - x))
            
    return -max_heap[0] if max_heap else 0


# ==========================================
# Exercise 3: K Closest Points to Origin
# ==========================================
# Time Complexity: O(N log K) where N is number of points
# Space Complexity: O(K) for the max-heap
def kClosest(points: list[list[int]], k: int) -> list[list[int]]:
    max_heap = []
    
    for x, y in points:
        dist = (x ** 2) + (y ** 2)
        heapq.heappush(max_heap, (-dist, x, y))
        if len(max_heap) > k:
            heapq.heappop(max_heap)
            
    return [[x, y] for dist, x, y in max_heap]


# ==========================================
# Exercise 4: Task Scheduler
# ==========================================
# Time Complexity: O(N) where N is the total number of tasks
# Space Complexity: O(1) since there are at most 26 different characters
def leastInterval(tasks: list[str], n: int) -> int:
    count = Counter(tasks)
    max_heap = [-cnt for cnt in count.values()]
    heapq.heapify(max_heap)
    
    time = 0
    q = deque() # pairs of [-cnt, idleTime]
    
    while max_heap or q:
        time += 1
        
        if max_heap:
            cnt = heapq.heappop(max_heap) + 1
            if cnt != 0:
                q.append([cnt, time + n])
                
        if q and q[0][1] == time:
            heapq.heappush(max_heap, q.popleft()[0])
            
    return time


# ==========================================
# Exercise 5: Kth Largest Element in an Array
# ==========================================
# Time Complexity: O(N log K)
# Space Complexity: O(K)
def findKthLargest(nums: list[int], k: int) -> int:
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]


# ==========================================
# Exercise 6: Find Median from Data Stream
# ==========================================
# Time Complexity: O(log N) per addNum, O(1) for findMedian
# Space Complexity: O(N)
class MedianFinder:
    def __init__(self):
        self.small = [] # Max-heap
        self.large = [] # Min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        
        # Balance
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
            
        # Ensure sizes are correct
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2.0


# ==========================================
# Exercise 7: Implement a MinHeap class from scratch
# ==========================================
# Time Complexity: O(log N) for push and pop
# Space Complexity: O(N)
class CustomMinHeap:
    def __init__(self):
        self.heap = []
        
    def push(self, val: int):
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)
        
    def pop(self) -> int:
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root
        
    def _sift_up(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self._sift_up(parent)
            
    def _sift_down(self, i):
        min_idx = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < len(self.heap) and self.heap[left] < self.heap[min_idx]:
            min_idx = left
        if right < len(self.heap) and self.heap[right] < self.heap[min_idx]:
            min_idx = right
            
        if min_idx != i:
            self.heap[i], self.heap[min_idx] = self.heap[min_idx], self.heap[i]
            self._sift_down(min_idx)


# ==========================================
# Exercise 8: Merge K sorted lists using heap
# ==========================================
# Time Complexity: O(N log K) where N is total elements, K is number of lists
# Space Complexity: O(K) for the heap
def merge_k_lists(lists: list[list[int]]) -> list[int]:
    min_heap = []
    
    # Init heap with the first element of each list
    for i, lst in enumerate(lists):
        if lst:
            # push (value, list_index, element_index)
            heapq.heappush(min_heap, (lst[0], i, 0))
            
    result = []
    
    while min_heap:
        val, list_idx, elem_idx = heapq.heappop(min_heap)
        result.append(val)
        
        # If there are more elements in the extracted list, push the next one
        if elem_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][elem_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, elem_idx + 1))
            
    return result
