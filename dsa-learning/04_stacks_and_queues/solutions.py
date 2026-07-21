"""
Phase 4: Stacks & Queues - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

from collections import deque

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Custom 1: Linked List Stack
class LinkedListStack:
    def __init__(self):
        self.head = None
        
    # Time Complexity: O(1)
    def push(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
        
    # Time Complexity: O(1)
    def pop(self):
        if not self.head:
            return None
        popped = self.head.val
        self.head = self.head.next
        return popped

# Valid Parentheses
# Time Complexity: O(N)
# Space Complexity: O(N)
def isValid(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
            
    return not stack

# Min Stack
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    # Time Complexity: O(1)
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    # Time Complexity: O(1)
    def pop(self) -> None:
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    # Time Complexity: O(1)
    def top(self) -> int:
        return self.stack[-1]

    # Time Complexity: O(1)
    def getMin(self) -> int:
        return self.min_stack[-1]

# Implement Queue using Stacks
class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []

    # Time Complexity: O(1)
    def push(self, x: int) -> None:
        self.s1.append(x)

    # Amortized Time Complexity: O(1)
    def pop(self) -> int:
        self.peek()
        return self.s2.pop()

    # Amortized Time Complexity: O(1)
    def peek(self) -> int:
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2[-1]

    # Time Complexity: O(1)
    def empty(self) -> bool:
        return not self.s1 and not self.s2

# Daily Temperatures
# Time Complexity: O(N)
# Space Complexity: O(N)
def dailyTemperatures(temperatures):
    res = [0] * len(temperatures)
    stack = [] # stores pairs: [temp, index]
    
    for i, t in enumerate(temperatures):
        while stack and t > stack[-1][0]:
            stackT, stackInd = stack.pop()
            res[stackInd] = i - stackInd
        stack.append([t, i])
        
    return res

# Evaluate Reverse Polish Notation
# Time Complexity: O(N)
# Space Complexity: O(N)
def evalRPN(tokens):
    stack = []
    
    for c in tokens:
        if c == "+":
            stack.append(stack.pop() + stack.pop())
        elif c == "-":
            a, b = stack.pop(), stack.pop()
            stack.append(b - a)
        elif c == "*":
            stack.append(stack.pop() * stack.pop())
        elif c == "/":
            a, b = stack.pop(), stack.pop()
            stack.append(int(b / a))
        else:
            stack.append(int(c))
            
    return stack[0]

# Sliding Window Maximum
# Time Complexity: O(N)
# Space Complexity: O(K)
def maxSlidingWindow(nums, k):
    res = []
    q = deque()  # stores indices
    l = r = 0
    
    while r < len(nums):
        # pop smaller values from q
        while q and nums[q[-1]] < nums[r]:
            q.pop()
        q.append(r)
        
        # remove left val from window
        if l > q[0]:
            q.popleft()
            
        if (r + 1) >= k:
            res.append(nums[q[0]])
            l += 1
            
        r += 1
        
    return res
