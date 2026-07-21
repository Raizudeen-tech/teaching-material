"""
Phase 3: Linked Lists - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

# === 1. Singly Linked List Node ===
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_head(self, val):
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node
        
    def insert_at_tail(self, val):
        new_node = ListNode(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        
    def display(self):
        curr = self.head
        elements = []
        while curr:
            elements.append(str(curr.val))
            curr = curr.next
        elements.append("Null")
        print(" -> ".join(elements))

print("=== Example 1: Building and Traversing ===")
ll = LinkedList()
ll.insert_at_tail(10)
ll.insert_at_tail(20)
ll.insert_at_head(5)
ll.display()

# === 2. Fast and Slow Pointer (Tortoise and Hare) ===
print("\n=== Example 2: Fast and Slow Pointers ===")
def find_middle(head):
    if not head:
        return None
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.val

print(f"Middle of list: {find_middle(ll.head)}")

# === 3. Doubly Linked List Node Basics ===
print("\n=== Example 3: Doubly Linked List Basics ===")
class DoublyNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None
        self.prev = None

node1 = DoublyNode(1)
node2 = DoublyNode(2)
node1.next = node2
node2.prev = node1
print(f"Node 1 next val: {node1.next.val}")
print(f"Node 2 prev val: {node2.prev.val}")
