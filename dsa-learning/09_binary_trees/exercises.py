"""
Phase 9: Trees — Binary Trees - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Maximum Depth of Binary Tree
# Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Input: root = [3,9,20,null,null,15,7] -> Output: 3
# Hint: Return 1 + max of left and right depths
def maxDepth(root: TreeNode) -> int:
    pass

# 2. Invert Binary Tree
# Link: https://leetcode.com/problems/invert-binary-tree/
# Input: root = [4,2,7,1,3,6,9] -> Output: [4,7,2,9,6,3,1]
# Hint: Swap left and right children recursively
def invertTree(root: TreeNode) -> TreeNode:
    pass

# 3. Same Tree
# Link: https://leetcode.com/problems/same-tree/
# Input: p = [1,2,3], q = [1,2,3] -> Output: True
# Hint: Check root values, then recursively check lefts and rights
def isSameTree(p: TreeNode, q: TreeNode) -> bool:
    pass

# 4. Binary Tree Level Order Traversal
# Link: https://leetcode.com/problems/binary-tree-level-order-traversal/
# Input: root = [3,9,20,null,null,15,7] -> Output: [[3],[9,20],[15,7]]
# Hint: Use a queue (BFS) and process node by level
def levelOrder(root: TreeNode) -> list[list[int]]:
    pass

# 5. Diameter of Binary Tree
# Link: https://leetcode.com/problems/diameter-of-binary-tree/
# Input: root = [1,2,3,4,5] -> Output: 3
# Hint: Diameter = left_height + right_height. Keep track of max diameter globally
def diameterOfBinaryTree(root: TreeNode) -> int:
    pass

# 6. Subtree of Another Tree
# Link: https://leetcode.com/problems/subtree-of-another-tree/
# Input: root = [3,4,5,1,2], subRoot = [4,1,2] -> Output: True
# Hint: You need a helper function to check if two trees are identical.
def isSubtree(root: TreeNode, subRoot: TreeNode) -> bool:
    pass

# 7. Binary Tree Right Side View
# Link: https://leetcode.com/problems/binary-tree-right-side-view/
# Input: root = [1,2,3,null,5,null,4] -> Output: [1,3,4]
# Hint: Use BFS, add the last element of each level
def rightSideView(root: TreeNode) -> list[int]:
    pass

# 8. Path Sum
# Link: https://leetcode.com/problems/path-sum/
# Input: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22 -> Output: True
# Hint: Subtract root.val from targetSum as you recurse
def hasPathSum(root: TreeNode, targetSum: int) -> bool:
    pass

# 9. Construct Binary Tree from Preorder and Inorder Traversal
# Link: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7] -> Output: [3,9,20,null,null,15,7]
# Hint: First element of preorder is the root. Find it in inorder to split left/right subtrees.
def buildTree(preorder: list[int], inorder: list[int]) -> TreeNode:
    pass

# 10. Custom Exercise: Tree construction
# Build a binary tree from an array representing a complete binary tree.
# For node at index i, left child is 2*i + 1, right child is 2*i + 2.
# Input: [1, 2, 3, 4, 5, 6, 7]
# Output: Returns root of a perfect tree
def construct_complete_tree(arr: list[int], i: int = 0) -> TreeNode:
    pass

if __name__ == "__main__":
    print("Run tests here...")
