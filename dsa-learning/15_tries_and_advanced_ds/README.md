# Phase 15: Tries & Advanced Data Structures

Welcome to Phase 15! In this section, we dive into advanced data structures like Tries, Segment Trees, and other specialized tools that help solve complex problems efficiently. These structures are frequently used in string manipulations, range queries, and grouping problems.

---

## 🎯 What You'll Learn
- What a Trie is and how it powers autocomplete systems.
- How to implement Trie operations (Insert, Search, StartsWith, Delete).
- The concept and use-cases of Segment Trees for range queries.
- A recap and advanced usage of Disjoint Set Union (Union-Find).
- An overview of Fenwick Trees (Binary Indexed Trees).
- How to choose the right data structure using a decision flowchart.

---

## 📚 Key Concepts

### 1. What is a Trie (Prefix Tree)?
A Trie (pronounced "try") is a tree-like data structure used to store a dynamic set or associative array where the keys are usually strings.

> 💡 **Analogy:** Imagine searching for a contact in your phonebook. If you want to find "Rahul", you first go to 'R', then 'a', then 'h', etc. A Trie structures data exactly like this. Every node represents a character, and every path down the tree represents a word or a prefix.

#### Trie Node Structure
Each node in a Trie typically contains:
- A mapping of characters to child nodes (e.g., an array of size 26 or a hash map).
- A boolean flag indicating if the node represents the end of a valid word.

### 2. Trie Operations
- **Insert:** Traverse the tree, creating new nodes for characters that don't exist.
- **Search:** Traverse the tree. If you reach the end of the word and the `is_end` flag is true, it's a match.
- **StartsWith:** Similar to search, but you only need to ensure the prefix path exists.
- **Delete:** Remove characters from the bottom up if they are no longer part of any other word.

### 3. Segment Trees
Segment trees are used to answer range queries (like sum, min, max over an array interval) and update array elements in $O(\log n)$ time.

> 💡 **Analogy:** Think of a company hierarchy. An employee (leaf node) knows their own sales. Their manager (parent node) knows the sum of sales for their team. The CEO (root node) knows the total company sales. Updating one employee's sales only requires updating their direct chain of command up to the CEO.

### 4. Disjoint Set Union (Union-Find)
Union-Find keeps track of a set of elements partitioned into a number of disjoint (non-overlapping) subsets. It supports:
- **Find:** Determine which subset an element is in.
- **Union:** Join two subsets into a single subset.

### 5. Fenwick Tree (Binary Indexed Tree)
A memory-efficient alternative to segment trees for range sum queries and point updates.

### 6. Decision Flowchart
- **Strings with prefix matching?** → Trie
- **Range Queries + Updates?** → Segment Tree or Fenwick Tree
- **Grouping / Connectivity?** → Union-Find
- **Frequent top/bottom item retrieval?** → Heap

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Trie** | A prefix tree used for efficient string matching. |
| **Segment Tree** | A tree data structure for storing intervals, or segments. |
| **Union-Find** | A data structure that tracks a set of elements partitioned into disjoint subsets. |
| **Path Compression** | An optimization in Union-Find to flatten the structure of the tree. |

---

## 💡 Practice Tips
1. In Tries, using a Hash Map for children is flexible, but an array of size 26 is faster for lowercase English letters.
2. For Word Search problems in matrices, always think of combining Backtracking (DFS) with a Trie.
3. Don't memorize Segment Tree code line by line; understand the divide-and-conquer strategy.

---

## 📝 What's Next?
- [ ] Implement a Trie from scratch.
- [ ] Solve autocomplete problems using a Trie.
- [ ] Understand how to build and query a basic Segment Tree.
