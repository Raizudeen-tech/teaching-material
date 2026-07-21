"""
Phase 9: Trees — Binary Trees - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def preorder_traversal(root):
    """Root, Left, Right"""
    if not root:
        return []
    return [root.val] + preorder_traversal(root.left) + preorder_traversal(root.right)

def inorder_traversal(root):
    """Left, Root, Right"""
    if not root:
        return []
    return inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right)

def inorder_iterative(root):
    res, stack = [], []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        res.append(curr.val)
        curr = curr.right
    return res

def postorder_traversal(root):
    """Left, Right, Root"""
    if not root:
        return []
    return postorder_traversal(root.left) + postorder_traversal(root.right) + [root.val]

def level_order_traversal(root):
    """BFS: Level by Level"""
    if not root:
        return []
    res = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        current_level = []
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        res.append(current_level)
    return res

def get_height(root):
    if not root:
        return 0
    return 1 + max(get_height(root.left), get_height(root.right))

def get_size(root):
    if not root:
        return 0
    return 1 + get_size(root.left) + get_size(root.right)

def build_tree(values):
    """Builds a tree from level-order values, e.g., [1, 2, 3, None, 4]"""
    if not values: return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

def print_tree(root, level=0, prefix="Root: "):
    """ASCII Visualization"""
    if root is not None:
        print(" " * (level * 4) + prefix + str(root.val))
        if root.left or root.right:
            print_tree(root.left, level + 1, "L--- ")
            print_tree(root.right, level + 1, "R--- ")

if __name__ == "__main__":
    # Create a tree
    #       1
    #      / \
    #     2   3
    #    / \   \
    #   4   5   6
    print("=== Example 1: Tree Traversals ===")
    root = build_tree([1, 2, 3, 4, 5, None, 6])
    print_tree(root)
    print(f"Preorder: {preorder_traversal(root)}")
    print(f"Inorder (recursive): {inorder_traversal(root)}")
    print(f"Inorder (iterative): {inorder_iterative(root)}")
    print(f"Postorder: {postorder_traversal(root)}")
    print(f"Level-order: {level_order_traversal(root)}")
    
    print("\n=== Example 2: Height and Size ===")
    print(f"Height: {get_height(root)}")
    print(f"Size (number of nodes): {get_size(root)}")
