"""
Phase 3: Linked Lists - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Custom Exercise 1: Build a linked list from a Python list
def build_linked_list(arr):
    pass

# Custom Exercise 2: Find length of linked list
def get_length(head):
    pass

# https://leetcode.com/problems/reverse-linked-list/
# Reverse Linked List (#206) - Easy ⭐
# input -> head = [1,2,3,4,5]
# output -> [5,4,3,2,1]
# Hint: Keep track of a `prev` and `curr` pointer, update `curr.next` to `prev`.
def reverseList(head):
    pass

# https://leetcode.com/problems/merge-two-sorted-lists/
# Merge Two Sorted Lists (#21) - Easy ⭐
# input -> list1 = [1,2,4], list2 = [1,3,4]
# output -> [1,1,2,3,4,4]
# Hint: Use a dummy node to easily build the merged list.
def mergeTwoLists(list1, list2):
    pass

# https://leetcode.com/problems/linked-list-cycle/
# Linked List Cycle (#141) - Easy ⭐
# input -> head = [3,2,0,-4], pos = 1
# output -> true
# Hint: Fast and Slow pointers. If they meet, there is a cycle.
def hasCycle(head):
    pass

# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# Remove Nth Node From End of List (#19) - Medium ⭐⭐
# input -> head = [1,2,3,4,5], n = 2
# output -> [1,2,3,5]
# Hint: Use two pointers. Move the first pointer `n` steps ahead, then move both together.
def removeNthFromEnd(head, n):
    pass

# https://leetcode.com/problems/reorder-list/
# Reorder List (#143) - Medium ⭐⭐
# input -> head = [1,2,3,4]
# output -> [1,4,2,3]
# Hint: Find middle, reverse second half, merge the two halves.
def reorderList(head):
    pass

# https://leetcode.com/problems/add-two-numbers/
# Add Two Numbers (#2) - Medium ⭐⭐
# input -> l1 = [2,4,3], l2 = [5,6,4]
# output -> [7,0,8]
# Hint: Traverse both lists, summing values and keeping track of a carry.
def addTwoNumbers(l1, l2):
    pass

# https://leetcode.com/problems/lru-cache/
# LRU Cache (#146) - Hard ⭐⭐⭐
# Hint: Combine a Doubly Linked List with a Hash Map (dictionary).
class LRUCache:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass
