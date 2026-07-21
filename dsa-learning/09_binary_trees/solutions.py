"""
Phase 9: Trees — Binary Trees - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Time Complexity: O(N)
# Space Complexity: O(H) where H is tree height
def maxDepth(root: TreeNode) -> int:
    if not root:
        return 0
    return 1 + max(maxDepth(root.left), maxDepth(root.right))

# Time Complexity: O(N)
# Space Complexity: O(H)
def invertTree(root: TreeNode) -> TreeNode:
    if not root:
        return None
    root.left, root.right = root.right, root.left
    invertTree(root.left)
    invertTree(root.right)
    return root

# Time Complexity: O(min(N, M))
# Space Complexity: O(min(H1, H2))
def isSameTree(p: TreeNode, q: TreeNode) -> bool:
    if not p and not q: return True
    if not p or not q or p.val != q.val: return False
    return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

# Time Complexity: O(N)
# Space Complexity: O(N) for queue
def levelOrder(root: TreeNode) -> list[list[int]]:
    if not root:
        return []
    res = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        res.append(level)
    return res

# Time Complexity: O(N)
# Space Complexity: O(H)
def diameterOfBinaryTree(root: TreeNode) -> int:
    max_d = 0
    def dfs(node):
        nonlocal max_d
        if not node: return 0
        left = dfs(node.left)
        right = dfs(node.right)
        max_d = max(max_d, left + right)
        return 1 + max(left, right)
    dfs(root)
    return max_d

# Time Complexity: O(N * M)
# Space Complexity: O(H)
def isSubtree(root: TreeNode, subRoot: TreeNode) -> bool:
    if not subRoot: return True
    if not root: return False
    
    if isSameTree(root, subRoot): return True
    return isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)

# Time Complexity: O(N)
# Space Complexity: O(D) where D is max width
def rightSideView(root: TreeNode) -> list[int]:
    if not root: return []
    res = []
    queue = deque([root])
    while queue:
        level_len = len(queue)
        for i in range(level_len):
            node = queue.popleft()
            if i == level_len - 1:
                res.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return res

# Time Complexity: O(N)
# Space Complexity: O(H)
def hasPathSum(root: TreeNode, targetSum: int) -> bool:
    if not root: return False
    if not root.left and not root.right:
        return root.val == targetSum
    return hasPathSum(root.left, targetSum - root.val) or hasPathSum(root.right, targetSum - root.val)

# Time Complexity: O(N^2) (or O(N) with hash map for inorder)
# Space Complexity: O(N)
def buildTree(preorder: list[int], inorder: list[int]) -> TreeNode:
    if not preorder or not inorder:
        return None
    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)
    root.left = buildTree(preorder[1:mid+1], inorder[:mid])
    root.right = buildTree(preorder[mid+1:], inorder[mid+1:])
    return root

# Time Complexity: O(N)
# Space Complexity: O(H)
def construct_complete_tree(arr: list[int], i: int = 0) -> TreeNode:
    if i < len(arr):
        node = TreeNode(arr[i])
        node.left = construct_complete_tree(arr, 2 * i + 1)
        node.right = construct_complete_tree(arr, 2 * i + 2)
        return node
    return None
