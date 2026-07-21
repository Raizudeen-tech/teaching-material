"""
Phase 3: Linked Lists - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Custom 1
# Time Complexity: O(N)
# Space Complexity: O(N) for creating nodes
def build_linked_list(arr):
    dummy = ListNode()
    curr = dummy
    for val in arr:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

# Custom 2
# Time Complexity: O(N)
# Space Complexity: O(1)
def get_length(head):
    length = 0
    curr = head
    while curr:
        length += 1
        curr = curr.next
    return length

# Reverse Linked List
# Time Complexity: O(N)
# Space Complexity: O(1)
def reverseList(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

# Merge Two Sorted Lists
# Time Complexity: O(N + M)
# Space Complexity: O(1)
def mergeTwoLists(list1, list2):
    dummy = ListNode()
    curr = dummy
    while list1 and list2:
        if list1.val < list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    curr.next = list1 if list1 else list2
    return dummy.next

# Linked List Cycle
# Time Complexity: O(N)
# Space Complexity: O(1)
def hasCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Remove Nth Node From End of List
# Time Complexity: O(N)
# Space Complexity: O(1)
def removeNthFromEnd(head, n):
    dummy = ListNode(0, head)
    left = dummy
    right = head
    
    for _ in range(n):
        right = right.next
        
    while right:
        left = left.next
        right = right.next
        
    left.next = left.next.next
    return dummy.next

# Reorder List
# Time Complexity: O(N)
# Space Complexity: O(1)
def reorderList(head):
    if not head:
        return
    
    # find middle
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
    # reverse second half
    second = slow.next
    prev = slow.next = None
    while second:
        tmp = second.next
        second.next = prev
        prev = second
        second = tmp
        
    # merge two halves
    first, second = head, prev
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first, second = tmp1, tmp2

# Add Two Numbers
# Time Complexity: O(max(N, M))
# Space Complexity: O(max(N, M))
def addTwoNumbers(l1, l2):
    dummy = ListNode()
    curr = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0
        
        val = val1 + val2 + carry
        carry = val // 10
        val = val % 10
        
        curr.next = ListNode(val)
        curr = curr.next
        
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
        
    return dummy.next

# LRU Cache
class DoublyNode:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  # map key to node
        
        self.left, self.right = DoublyNode(), DoublyNode()
        self.left.next, self.right.prev = self.right, self.left
        
    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
        
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.prev, node.next = prev, nxt

    # Time Complexity: O(1)
    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    # Time Complexity: O(1)
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = DoublyNode(key, value)
        self.insert(self.cache[key])
        
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
