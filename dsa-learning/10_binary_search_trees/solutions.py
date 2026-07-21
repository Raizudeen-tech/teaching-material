"""
Phase 10: Trees — Binary Search Trees - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Time Complexity: O(H) where H is height of tree
# Space Complexity: O(1) iteratively or O(H) recursively
def searchBST(root: TreeNode, val: int) -> TreeNode:
    curr = root
    while curr:
        if val == curr.val:
            return curr
        elif val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None

# Time Complexity: O(N)
# Space Complexity: O(H)
def isValidBST(root: TreeNode) -> bool:
    def validate(node, low=-float('inf'), high=float('inf')):
        if not node:
            return True
        if node.val <= low or node.val >= high:
            return False
        return (validate(node.left, low, node.val) and 
                validate(node.right, node.val, high))
    return validate(root)

# Time Complexity: O(H + K)
# Space Complexity: O(H)
def kthSmallest(root: TreeNode, k: int) -> int:
    stack = []
    curr = root
    while stack or curr:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
    return -1

# Time Complexity: O(H)
# Space Complexity: O(1) iterative
def lowestCommonAncestor(root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
    curr = root
    while curr:
        if p.val > curr.val and q.val > curr.val:
            curr = curr.right
        elif p.val < curr.val and q.val < curr.val:
            curr = curr.left
        else:
            return curr
    return None

# Time Complexity: O(N)
# Space Complexity: O(log N) for call stack
def sortedArrayToBST(nums: list[int]) -> TreeNode:
    def build(left, right):
        if left > right:
            return None
        mid = (left + right) // 2
        root = TreeNode(nums[mid])
        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)
        return root
    return build(0, len(nums) - 1)

# Time Complexity: O(H)
# Space Complexity: O(H)
def deleteNode(root: TreeNode, key: int) -> TreeNode:
    if not root:
        return root
    
    if key < root.val:
        root.left = deleteNode(root.left, key)
    elif key > root.val:
        root.right = deleteNode(root.right, key)
    else:
        if not root.left:
            return root.right
        elif not root.right:
            return root.left
        
        # Find min from right subtree
        curr = root.right
        while curr.left:
            curr = curr.left
            
        root.val = curr.val
        root.right = deleteNode(root.right, root.val)
        
    return root

# Time Complexity: Insert O(H), Contains O(H)
# Space Complexity: O(1) iterative
class CustomBST:
    def __init__(self):
        self.root = None
    
    def insert(self, val: int):
        if not self.root:
            self.root = TreeNode(val)
            return
        curr = self.root
        while True:
            if val < curr.val:
                if not curr.left:
                    curr.left = TreeNode(val)
                    return
                curr = curr.left
            elif val > curr.val:
                if not curr.right:
                    curr.right = TreeNode(val)
                    return
                curr = curr.right
            else:
                return # Duplicate
    
    def contains(self, val: int) -> bool:
        curr = self.root
        while curr:
            if val == curr.val:
                return True
            elif val < curr.val:
                curr = curr.left
            else:
                curr = curr.right
        return False

# Time Complexity: O(H)
# Space Complexity: O(1)
def floor_and_ceiling(root: TreeNode, key: int) -> tuple[int, int]:
    floor = None
    ceil = None
    
    curr = root
    while curr:
        if curr.val == key:
            return (curr.val, curr.val)
        elif key < curr.val:
            ceil = curr.val
            curr = curr.left
        else:
            floor = curr.val
            curr = curr.right
            
    return (floor, ceil)
