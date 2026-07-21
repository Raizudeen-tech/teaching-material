# Phase 11: Heaps & Priority Queues

Welcome to Phase 11! In this phase, we dive into **Heaps** and **Priority Queues**, specialized structures that excel at finding the minimum or maximum element in a dataset incredibly fast. Whether you're building a hospital triage system or scheduling computer tasks, heaps are the tool of choice.

---

## 🎯 What You'll Learn
- Understand the properties of Min-Heaps and Max-Heaps
- Implement a heap from scratch using an array
- Perform heap operations: insert, extract, and peek
- Build a heap efficiently in O(n) time using Heapify
- Implement Heap Sort
- Utilize Python's `heapq` module
- Master the Top-K and Two-Heap patterns for solving complex problems

---

## 📚 Key Concepts

### 1. What is a Heap?
A heap is a specialized tree-based data structure that satisfies two main properties:
1. **Complete Binary Tree:** Every level of the tree is fully filled, except possibly the last level, which is filled from left to right.
2. **Heap Property:**
   - **Min-Heap:** The value of each parent node is less than or equal to the values of its children. The smallest element is always at the root.
   - **Max-Heap:** The value of each parent node is greater than or equal to the values of its children. The largest element is always at the root.

> 💡 **Analogy:** Think of a Min-Heap like a queue outside an ATM where the person with the most urgent need (smallest wait time/highest priority) is always standing at the front. When that person leaves, the next most urgent person takes their place.

### 2. Heap as an Array
Despite being a tree conceptually, a heap is usually implemented using a flat array. Because it's a complete binary tree, we can use simple math to find parents and children!

For a node at index `i`:
- **Left Child:** `2 * i + 1`
- **Right Child:** `2 * i + 2`
- **Parent:** `(i - 1) // 2`

### 3. Heap Operations
- **Insert (Sift Up / Bubble Up):** Add the new element to the end of the array, then swap it with its parent until the heap property is restored. *Time: O(log n)*
- **Extract (Sift Down / Bubble Down):** Remove the root (min/max), replace it with the last element in the array, and swap it down with its smallest (or largest) child until the heap property is restored. *Time: O(log n)*
- **Peek:** Just look at the root element! *Time: O(1)*

### 4. Heapify
Building a heap by inserting elements one by one takes O(n log n) time. However, **Heapify** can build a heap from an unsorted array in **O(n)** time. It works by sifting down elements starting from the last non-leaf node up to the root.

### 5. Priority Queue
A Priority Queue is an abstract data type similar to a regular queue or stack, but each element has a "priority" associated with it. An element with high priority is served before an element with low priority. A Heap is the most common way to implement a Priority Queue.

### 6. Python's `heapq`
Python has a built-in module `heapq` that provides min-heap functionality on regular lists.
```python
import heapq
arr = [5, 2, 8, 1]
heapq.heapify(arr)       # Transforms list into a heap in O(n): [1, 2, 8, 5]
heapq.heappush(arr, 3)   # Pushes 3 into the heap
min_val = heapq.heappop(arr) # Pops and returns the smallest item (1)
```
*(Note: Python only has a built-in Min-Heap. For a Max-Heap, you invert the values by multiplying them by -1).*

### 7. Patterns
- **Top-K Pattern:** When asked to find the K largest or K smallest elements, use a heap of size K.
  - Find K *largest*: Use a Min-Heap of size K.
  - Find K *smallest*: Use a Max-Heap of size K.
- **Two-Heap Pattern:** Used to dynamically find the median of a stream of numbers. Keep the smaller half in a Max-Heap and the larger half in a Min-Heap.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Complete Binary Tree** | A tree where all levels except possibly the last are completely filled, with nodes filled from left to right. |
| **Heap Property** | The relationship between parent and child nodes (parent <= children for Min-Heap). |
| **Sift Up / Bubble Up** | Moving an element up the tree to restore the heap property after insertion. |
| **Sift Down** | Moving an element down the tree to restore the heap property after extracting the root. |
| **Heapify** | The process of converting an array into a heap structure. |

---

## 💡 Practice Tips
1. When dealing with "Top K" or "Kth largest/smallest" problems, a heap is almost always the answer.
2. In Python, remember to negate values `-x` if you need a Max-Heap since `heapq` only provides Min-Heaps natively.
3. Don't confuse heap memory (where objects are allocated) with the heap data structure!
4. The root of a min-heap in an array `arr` is always at `arr[0]`.

---

## 📝 What's Next?
You should now be able to:
- [ ] Understand how heaps are represented in arrays
- [ ] Write your own MinHeap class from scratch
- [ ] Use Python's `heapq` module confidently
- [ ] Recognize when to use the Top-K and Two-Heap patterns
