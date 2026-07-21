# Phase 3: Linked Lists
Welcome to Phase 3! In this section, we'll explore Linked Lists, a fundamental data structure that overcomes some of the limitations of arrays. Unlike arrays, linked lists do not store elements in contiguous memory locations, offering dynamic size and efficient insertions/deletions.

---

## 🎯 What You'll Learn
- What a Linked List is and how it differs from an Array
- Singly and Doubly Linked Lists
- Building a Linked List from scratch
- Key operations: Traversal, Insertion, Deletion, Search
- The Fast and Slow Pointer technique (Tortoise and Hare)

---

## 📚 Key Concepts

### 1. What is a Linked List?
A linked list is a linear data structure where elements are not stored at contiguous memory locations. Instead, each element (called a **Node**) points to the next.

> 💡 **Analogy:** Think of a treasure hunt organized by Priya. She gives you the first clue (Head). That clue tells you where to find the next clue, which tells you where to find the next, until you reach the treasure (the end, pointing to nothing/Null).

### 2. Singly Linked List
Each node has two parts:
- **Data**: The value stored
- **Next**: A pointer/reference to the next node

```text
[Head] -> [Data|Next] -> [Data|Next] -> [Data|Next] -> Null
```

### 3. Key Operations
- **Traversal**: Visiting each node from Head to Null. (O(N))
- **Insertion**: Adding a node at the head (O(1)), tail (O(N) or O(1) with tail pointer), or middle (O(N)).
- **Deletion**: Removing a node from head (O(1)), tail (O(N)), or middle (O(N)).
- **Search**: Finding a value. (O(N))

### 4. Doubly Linked List
Each node has a `prev` pointer in addition to `next`. This allows traversal in both directions!

```text
Null <- [Prev|Data|Next] <-> [Prev|Data|Next] -> Null
```

### 5. Fast and Slow Pointers (Tortoise and Hare)
A powerful pattern where two pointers move at different speeds (e.g., slow moves 1 step, fast moves 2 steps). Great for finding the middle of a list or detecting cycles.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| Node | The fundamental building block of a linked list containing data and a pointer. |
| Head | The first node in a linked list. |
| Tail | The last node in a linked list (its next pointer is Null). |
| Pointer/Reference | A variable that stores the memory address of another object. |
| Cycle | When a node's next pointer points to a previous node, creating an infinite loop. |

---

## 💡 Practice Tips
1. **Always draw it out!** Linked list problems are much easier when you visualize the pointers.
2. Be careful not to lose the `head` pointer. Use a temporary/dummy variable (like `curr = head`) for traversing.
3. Don't forget to handle edge cases: empty list, single node list, modifying the head or tail.
4. When deleting or inserting, update the pointers in the correct order to avoid losing the rest of the list.

---

## 📝 What's Next?
- [ ] Understand Node and LinkedList structures
- [ ] Implement insertion, deletion, and traversal
- [ ] Apply the Fast & Slow pointer pattern
- [ ] Master reversing a linked list
