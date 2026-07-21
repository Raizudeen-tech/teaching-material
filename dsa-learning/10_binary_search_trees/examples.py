"""
Phase 10: Trees — Binary Search Trees - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        if not self.root:
            self.root = TreeNode(val)
            return
        
        curr = self.root
        while True:
            if val < curr.val:
                if not curr.left:
                    curr.left = TreeNode(val)
                    break
                curr = curr.left
            elif val > curr.val:
                if not curr.right:
                    curr.right = TreeNode(val)
                    break
                curr = curr.right
            else:
                break # Duplicate, ignore

    def search(self, val):
        curr = self.root
        while curr:
            if val == curr.val:
                return True
            elif val < curr.val:
                curr = curr.left
            else:
                curr = curr.right
        return False

    def find_min(self, node):
        curr = node
        while curr and curr.left:
            curr = curr.left
        return curr

    def find_max(self, node):
        curr = node
        while curr and curr.right:
            curr = curr.right
        return curr

    def delete(self, root, val):
        if not root:
            return root
        
        if val < root.val:
            root.left = self.delete(root.left, val)
        elif val > root.val:
            root.right = self.delete(root.right, val)
        else:
            # Node to delete found
            
            # Case 1 & 2: No child or 1 child
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            
            # Case 3: Two children
            # Get inorder successor (smallest in the right subtree)
            successor = self.find_min(root.right)
            # Copy the inorder successor's content to this node
            root.val = successor.val
            # Delete the inorder successor
            root.right = self.delete(root.right, successor.val)
            
        return root

def inorder_traversal(root):
    res = []
    def inorder(node):
        if node:
            inorder(node.left)
            res.append(node.val)
            inorder(node.right)
    inorder(root)
    return res

def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if not root:
        return True
    if not (min_val < root.val < max_val):
        return False
    return is_valid_bst(root.left, min_val, root.val) and is_valid_bst(root.right, root.val, max_val)

if __name__ == "__main__":
    bst = BST()
    print("=== Example 1: Insertion ===")
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)
    print(f"Inserted {values}")
    
    print("\n=== Example 2: Inorder Traversal ===")
    print(f"Sorted output: {inorder_traversal(bst.root)}")
    
    print("\n=== Example 3: Search ===")
    print(f"Search for 40: {bst.search(40)}")
    print(f"Search for 90: {bst.search(90)}")
    
    print("\n=== Example 4: Validation ===")
    print(f"Is valid BST? {is_valid_bst(bst.root)}")
    
    print("\n=== Example 5: Deletion ===")
    print("Deleting 20 (Leaf)...")
    bst.root = bst.delete(bst.root, 20)
    print(f"After deletion: {inorder_traversal(bst.root)}")
    
    print("Deleting 30 (One child: 40)...")
    bst.root = bst.delete(bst.root, 30)
    print(f"After deletion: {inorder_traversal(bst.root)}")
    
    print("Deleting 50 (Two children)...")
    bst.root = bst.delete(bst.root, 50)
    print(f"After deletion: {inorder_traversal(bst.root)}")
