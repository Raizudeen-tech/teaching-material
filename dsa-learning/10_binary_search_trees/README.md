Phase 10: Trees — Binary Search Trees
Welcome to Phase 10! In the previous phase, we explored general Binary Trees. Now, we add a specific ordering rule to make searching lightning fast. Enter the Binary Search Tree (BST).

---

## 🎯 What You'll Learn
- Understand the BST property.
- Differentiate between a regular Binary Tree and a BST.
- Perform search, insert, and delete operations.
- Understand the 3 cases of deletion.
- Leverage the in-order traversal property.
- Understand balanced vs unbalanced BSTs conceptually.

---

## 📚 Key Concepts

### 1. The BST Property
For ANY node in a Binary Search Tree:
- All nodes in its **left subtree** have values **less than** the node's value.
- All nodes in its **right subtree** have values **greater than** the node's value.
*(Duplicates are either not allowed, or handled by placing them consistently on one side).*

> 💡 **Analogy:** Think of a dictionary or a phone book. If you're looking for "Rahul" and you open the book to "Priya", you know Rahul comes *after* Priya, so you completely ignore the first half of the book!

### 2. BST vs Regular Binary Tree
In a regular binary tree, data is placed anywhere. Finding a value takes $O(N)$ time. In a BST, finding a value takes $O(h)$ time, where $h$ is the height of the tree. If the tree is balanced, $h = \log N$.

### 3. Operations
- **Search:** Compare target with root. If smaller, go left. If larger, go right. Repeat. $O(\log N)$ average.
- **Insert:** Same as search, until you hit a `None` (empty spot). Place the new node there.
- **Delete:** The trickiest operation! It has 3 cases:
  1. **Leaf node:** Just remove it.
  2. **One child:** Remove it and link its parent directly to its child.
  3. **Two children:** Find the in-order successor (smallest node in the right subtree) or in-order predecessor (largest in left subtree). Replace the node's value with that successor's value, then delete the successor.

### 4. The Magic of In-order Traversal
If you perform an **In-order Traversal (Left, Root, Right)** on a BST, you will visit the nodes in **perfectly sorted, ascending order**! This is the most important property to remember for BST problems.

### 5. Balanced vs Unbalanced BSTs
If you insert sorted data (e.g., 1, 2, 3, 4, 5) into a basic BST, it becomes a straight line (a linked list!).
- Search becomes $O(N)$.
To fix this, we use self-balancing BSTs like **AVL Trees** or **Red-Black Trees** (these automatically rotate nodes upon insertion to maintain a $O(\log N)$ height).

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| In-order Successor | The node with the smallest value greater than the current node. |
| In-order Predecessor | The node with the largest value smaller than the current node. |
| Balanced | The height is kept to a minimum ($O(\log N)$). |

---

## 💡 Practice Tips
1. **Leverage the property.** Don't search both sides if you don't have to!
2. **In-order = Sorted.** If a problem asks to validate a BST or find the Kth smallest, think in-order traversal.
3. **Use the limits approach.** When validating a BST, pass a minimum and maximum allowed value down the recursive calls.

---

## 📝 What's Next?
- [ ] Implement search and insert.
- [ ] Understand and implement delete.
- [ ] Solve validation and lowest common ancestor problems.
