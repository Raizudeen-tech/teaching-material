# Phase 4: Stacks & Queues
Welcome to Phase 4! Stacks and queues are sequential collections that control how elements are added and removed. They are conceptually simple but incredibly powerful for solving complex algorithmic problems.

---

## 🎯 What You'll Learn
- Stack concepts (LIFO) and real-world applications
- Queue concepts (FIFO) and real-world applications
- Implementing Stacks and Queues using lists, linked lists, and `collections.deque`
- The Monotonic Stack pattern
- Deques (Double-Ended Queues)

---

## 📚 Key Concepts

### 1. Stack (LIFO)
A Stack follows the **Last-In, First-Out (LIFO)** principle. The last element added is the first one removed.

> 💡 **Analogy:** Think of a stack of plates in a cafeteria. When Rahul washes a plate, he puts it on top of the stack. When someone needs a plate, they take one from the top.

**Core Operations:**
- `push(item)`: Add an item to the top.
- `pop()`: Remove and return the top item.
- `peek()`: Return the top item without removing it.

### 2. Queue (FIFO)
A Queue follows the **First-In, First-Out (FIFO)** principle. The first element added is the first one removed.

> 💡 **Analogy:** Think of a line of people waiting for movie tickets. The first person in line gets their ticket first, and new people join at the back.

**Core Operations:**
- `enqueue(item)` / `push`: Add an item to the back.
- `dequeue()` / `pop`: Remove and return the item from the front.

### 3. Implementations
- **Python List for Stacks**: Fast `append()` and `pop()`, making it great for stacks.
- **Python `collections.deque` for Queues**: A double-ended queue. Using lists for queues is slow because `pop(0)` takes O(N). `deque.popleft()` is O(1)!

### 4. The Monotonic Stack Pattern
A stack whose elements are strictly increasing or decreasing. It's often used to find the "Next Greater Element" in an array.

### 5. Deque (Double-Ended Queue)
A queue where you can add and remove elements from BOTH ends in O(1) time. `collections.deque` is the go-to implementation in Python.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| LIFO | Last-In, First-Out |
| FIFO | First-In, First-Out |
| Enqueue | Adding an element to a queue |
| Dequeue | Removing an element from a queue |
| Monotonic | Consistently increasing or decreasing |

---

## 💡 Practice Tips
1. In Python, always use `collections.deque` for Queues, NEVER `list.pop(0)`.
2. Stacks are perfect for problems involving matching pairs (like parentheses) or parsing expressions.
3. If a problem asks for the "Next Greater" or "Previous Smaller" element, strongly consider a Monotonic Stack.

---

## 📝 What's Next?
- [ ] Master stack and queue implementations
- [ ] Solve classical matching parentheses problems
- [ ] Understand and apply the monotonic stack
- [ ] Evaluate mathematical expressions using stacks
