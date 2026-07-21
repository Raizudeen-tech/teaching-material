"""
Phase 4: Stacks & Queues - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

from collections import deque

print("=== Example 1: Stack using List ===")
class Stack:
    def __init__(self):
        self.items = []
        
    def push(self, item):
        self.items.append(item)
        
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
        
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
        
    def is_empty(self):
        return len(self.items) == 0

s = Stack()
s.push(1)
s.push(2)
s.push(3)
print(f"Popped: {s.pop()}")
print(f"Top element: {s.peek()}")

print("\n=== Example 2: Queue using collections.deque ===")
class Queue:
    def __init__(self):
        self.items = deque()
        
    def enqueue(self, item):
        self.items.append(item)
        
    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        return None
        
    def is_empty(self):
        return len(self.items) == 0

q = Queue()
q.enqueue("Rahul")
q.enqueue("Priya")
print(f"Served: {q.dequeue()}")
print(f"Next in line: {q.items[0]}")

print("\n=== Example 3: Balanced Parentheses ===")
def is_balanced(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0

print(f"Is '()[]{{}}' balanced? {is_balanced('()[]{}')}")
print(f"Is '([)]' balanced? {is_balanced('([)]')}")

print("\n=== Example 4: Monotonic Stack (Next Greater Element) ===")
# Find the next greater element for each number in the array
def next_greater_elements(nums):
    res = [-1] * len(nums)
    stack = [] # Stores indices
    
    for i, num in enumerate(nums):
        while stack and nums[stack[-1]] < num:
            idx = stack.pop()
            res[idx] = num
        stack.append(i)
    return res

nums = [2, 1, 2, 4, 3]
print(f"Array: {nums}")
print(f"Next Greater: {next_greater_elements(nums)}")
