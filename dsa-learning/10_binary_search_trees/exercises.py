"""
Phase 10: Trees — Binary Search Trees - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Search in a Binary Search Tree
# Link: https://leetcode.com/problems/search-in-a-binary-search-tree/
# Input: root = [4,2,7,1,3], val = 2 -> Output: [2,1,3]
# Hint: Use the BST property to navigate left or right
def searchBST(root: TreeNode, val: int) -> TreeNode:
    pass

# 2. Validate Binary Search Tree
# Link: https://leetcode.com/problems/validate-binary-search-tree/
# Input: root = [2,1,3] -> Output: True
# Hint: Pass min and max boundaries down the recursive calls
def isValidBST(root: TreeNode) -> bool:
    pass

# 3. Kth Smallest Element in a BST
# Link: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
# Input: root = [3,1,4,null,2], k = 1 -> Output: 1
# Hint: In-order traversal visits nodes in ascending order
def kthSmallest(root: TreeNode, k: int) -> int:
    pass

# 4. Lowest Common Ancestor of a Binary Search Tree
# Link: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8 -> Output: 6
# Hint: If both p and q are smaller than root, LCA is in left subtree. If both larger, right. Else, it's the root!
def lowestCommonAncestor(root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
    pass

# 5. Convert Sorted Array to Binary Search Tree
# Link: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
# Input: nums = [-10,-3,0,5,9] -> Output: [0,-3,9,-10,null,5]
# Hint: The middle element of the array should be the root to keep it height-balanced
def sortedArrayToBST(nums: list[int]) -> TreeNode:
    pass

# 6. Delete Node in a BST
# Link: https://leetcode.com/problems/delete-node-in-a-bst/
# Input: root = [5,3,6,2,4,null,7], key = 3 -> Output: [5,4,6,2,null,null,7]
# Hint: Find the node. If it has 2 children, swap its value with its in-order successor, then delete the successor.
def deleteNode(root: TreeNode, key: int) -> TreeNode:
    pass

# 7. Custom Exercise: Build a complete BST class from scratch ⭐⭐
# Implement a class CustomBST with `insert(val)` and `contains(val)` methods.
class CustomBST:
    def __init__(self):
        self.root = None
    
    def insert(self, val: int):
        pass
    
    def contains(self, val: int) -> bool:
        pass

# 8. Custom Exercise: Find floor and ceiling in BST ⭐⭐
# Floor: greatest element <= key. Ceiling: smallest element >= key
def floor_and_ceiling(root: TreeNode, key: int) -> tuple[int, int]:
    # Return (floor, ceiling). Use None if they don't exist.
    pass

if __name__ == "__main__":
    print("Run tests here...")
