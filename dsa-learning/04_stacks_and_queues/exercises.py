"""
Phase 4: Stacks & Queues - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# Custom Exercise 1: Implement a Stack using a Linked List
class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LinkedListStack:
    def __init__(self):
        pass
    def push(self, val):
        pass
    def pop(self):
        pass

# https://leetcode.com/problems/valid-parentheses/
# Valid Parentheses (#20) - Easy ⭐
# input -> s = "()[]{}"
# output -> true
# Hint: Use a stack to keep track of opening brackets.
def isValid(s):
    pass

# https://leetcode.com/problems/min-stack/
# Min Stack (#155) - Medium ⭐⭐
# Hint: Use a secondary stack or store tuples (val, current_min) in one stack.
class MinStack:
    def __init__(self):
        pass
    def push(self, val: int) -> None:
        pass
    def pop(self) -> None:
        pass
    def top(self) -> int:
        pass
    def getMin(self) -> int:
        pass

# https://leetcode.com/problems/implement-queue-using-stacks/
# Implement Queue using Stacks (#232) - Easy ⭐
# Hint: You need two stacks. When popping, transfer elements from stack1 to stack2 if stack2 is empty.
class MyQueue:
    def __init__(self):
        pass
    def push(self, x: int) -> None:
        pass
    def pop(self) -> int:
        pass
    def peek(self) -> int:
        pass
    def empty(self) -> bool:
        pass

# https://leetcode.com/problems/daily-temperatures/
# Daily Temperatures (#739) - Medium ⭐⭐
# input -> temperatures = [73,74,75,71,69,72,76,73]
# output -> [1,1,4,2,1,1,0,0]
# Hint: Monotonic decreasing stack storing indices.
def dailyTemperatures(temperatures):
    pass

# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Evaluate Reverse Polish Notation (#150) - Medium ⭐⭐
# input -> tokens = ["2","1","+","3","*"]
# output -> 9
# Hint: Push numbers. When you see an operator, pop two numbers, apply the operator, and push the result.
def evalRPN(tokens):
    pass

# https://leetcode.com/problems/sliding-window-maximum/
# Sliding Window Maximum (#239) - Hard ⭐⭐⭐
# input -> nums = [1,3,-1,-3,5,3,6,7], k = 3
# output -> [3,3,5,5,6,7]
# Hint: Use a Monotonic Queue (collections.deque) storing indices to keep track of the maximums.
def maxSlidingWindow(nums, k):
    pass
