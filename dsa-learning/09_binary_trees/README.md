Phase 9: Trees — Binary Trees
Welcome to Phase 9! We are moving from linear data structures (arrays, linked lists, stacks, queues) to hierarchical ones. Trees are everywhere in computer science—from file systems to databases to AI decision making.

---

## 🎯 What You'll Learn
- Understand tree terminology and structure.
- Master Binary Trees and their properties.
- Implement Depth-First Search (DFS) traversals: Preorder, Inorder, Postorder.
- Implement Breadth-First Search (BFS) / Level-order traversal.
- Solve tree problems using recursion.

---

## 📚 Key Concepts

### 1. What is a Tree?
A tree is a non-linear data structure consisting of nodes connected by edges, forming a hierarchy. Unlike arrays or linked lists where there is only one path, trees branch out.

> 💡 **Analogy:** Think of an organizational chart in a company. The CEO is at the top (root). They manage VPs, who manage Directors, who manage Managers, who manage Employees (leaves). Or think of a family tree, tracing ancestry!

### 2. Binary Trees
A Binary Tree is a tree where each node has at most two children: a **left child** and a **right child**.

### 3. Tree Traversals
Since a tree isn't linear, there are multiple ways to visit all its nodes.

**Depth-First Search (DFS):** Goes deep before going wide.
- **Preorder (Root, Left, Right):** Useful for making a copy of a tree.
- **Inorder (Left, Root, Right):** Visits nodes in ascending order for BSTs.
- **Postorder (Left, Right, Root):** Useful for deleting a tree.

**Breadth-First Search (BFS):** Goes wide before going deep.
- **Level-order:** Visits nodes level by level, top to bottom, left to right.

```text
       A
      / \
     B   C
    / \   \
   D   E   F

Preorder:  A -> B -> D -> E -> C -> F
Inorder:   D -> B -> E -> A -> C -> F
Postorder: D -> E -> B -> F -> C -> A
Level-order: A -> B -> C -> D -> E -> F
```

### 4. Binary Tree Properties
- **Full Binary Tree:** Every node has either 0 or 2 children.
- **Complete Binary Tree:** All levels are completely filled except possibly the last, which is filled from left to right.
- **Perfect Binary Tree:** All internal nodes have 2 children and all leaves are at the same level.
- **Balanced Binary Tree:** The height of the left and right subtrees of any node differs by at most 1.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| Root | The top node of the tree. |
| Edge | The connection between two nodes. |
| Child | A node directly connected to another node when moving away from the root. |
| Parent | The converse notion of a child. |
| Leaf | A node with no children. |
| Height | Number of edges on the longest path from a node to a leaf. |
| Depth | Number of edges from the root to a node. |
| Level | All nodes at the same depth. |

---

## 💡 Practice Tips
1. **Recursion is your best friend.** Most tree problems can be solved recursively. Think about the base case (empty tree or leaf node).
2. **Identify the traversal needed.** Does the problem require you to process the root before its children? Preorder. Children before root? Postorder.
3. **Trust the recursive leap of faith.** Assume your function works for the left and right subtrees. Then, what do you do with those results to solve the problem for the current root?
4. **Use a Queue for BFS.** When dealing with levels or shortest paths in unweighted trees, BFS with a queue is the way to go.

---

## 📝 What's Next?
- [ ] Understand the structure of a TreeNode.
- [ ] Implement and trace recursive DFS traversals.
- [ ] Implement BFS using a queue.
- [ ] Calculate the height of a tree and count its nodes.
