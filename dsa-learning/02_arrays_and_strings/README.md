Phase 2: Arrays & Strings
Welcome to Arrays and Strings! These are the foundational blocks for most coding interviews. Mastering the core techniques here will pay massive dividends as we move to more complex structures.

---

## 🎯 What You'll Learn
- How dynamic arrays (Python Lists) work under the hood.
- Common array and string operations and their time complexities.
- The **Two Pointer** technique for efficient searching and sorting.
- The **Sliding Window** technique for subarray and substring problems.
- Frequency counting, prefix sums, and other common patterns.
- Trade-offs between in-place modifications vs extra space.

---

## 📚 Key Concepts

### 1. Array Fundamentals
In Python, `list` is a dynamic array. It means it automatically resizes itself when it gets full.
- **Accessing by index:** `O(1)` (e.g., `arr[3]`)
- **Appending to end:** `O(1)` amortized (e.g., `arr.append(x)`)
- **Inserting/Deleting at start/middle:** `O(n)` (elements must shift)

> 💡 **Analogy:** Think of an array like a row of seats in a cinema. Finding who sits in seat 5 is instant O(1). But if someone new wants to sit at the front (seat 1), everyone else has to shift one seat down O(n).

### 2. Two Pointer Technique
Use two variables (pointers) to traverse the array from different starting points (usually start and end) to meet in the middle.
- **When to use:** Sorted arrays, reversing arrays, finding pairs.
- **Visual:** `[ L -> ... <- R ]`

### 3. Sliding Window Technique
Maintains a "window" (a subset of the array/string) that slides over the data to solve problems involving contiguous sequences (subarrays/substrings).
- **When to use:** Max sum subarray, longest substring without repeating characters.
- **Visual:** `[  [ window ] -> ]`

### 4. String Manipulation
Strings are immutable in Python. Modifying a string creates a new string.
- Joining a list of characters: `"".join(char_list)` is `O(n)`
- String concatenation: `s += char` in a loop can be `O(n^2)` in some languages, though Python optimizes this.

### 5. Prefix Sums
Precomputing the sum of elements up to each index allows answering sum queries in `O(1)` time.
`prefix[i] = prefix[i-1] + arr[i]`

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| Subarray | A contiguous sequence of elements within an array. |
| Subsequence | A sequence derived by deleting elements without changing the order. |
| Immutable | Cannot be changed after creation (like Python strings). |

---

## 💡 Practice Tips
1. For string problems, think about using a hash map (dictionary) or a fixed array of size 26 (for character counts).
2. If the array is sorted, Two Pointers or Binary Search are strong candidates.
3. If you need a contiguous subarray/substring, think Sliding Window.

---

## 📝 What's Next?
- [ ] I can write a two-pointer solution to reverse an array.
- [ ] I understand the difference between a sliding window and two independent pointers.
- [ ] I can explain why strings are immutable in Python.
