Phase 1: Big O Notation & Complexity Analysis
Welcome to the very first phase of your Data Structures & Algorithms journey! Before we start writing fancy algorithms, we need a way to measure how "good" an algorithm is. That's where Big O notation comes in. Think of it as a grading system for your code's performance.

---

## 🎯 What You'll Learn
- Understand what algorithms and data structures are.
- Learn why complexity analysis is crucial in software engineering.
- Differentiate between Time and Space complexity.
- Master Big O, Big Ω, and Big Θ notations.
- Recognize common time complexities (O(1), O(log n), O(n), etc.).
- Learn to analyze code patterns to determine complexity.
- Understand why brute-force solutions get TLE (Time Limit Exceeded) on LeetCode.

---

## 📚 Key Concepts

### 1. What is an algorithm? What is a data structure?
- **Algorithm:** A step-by-step set of instructions to solve a specific problem. Like a recipe for making chai.
- **Data Structure:** A way of organizing and storing data so it can be accessed and modified efficiently. Like choosing between a jar or a compartmentalized box to store spices.

> 💡 **Analogy:** If you want to make Biryani (the goal), the Data Structure is your kitchen setup (pots, pans, spice rack), and the Algorithm is the recipe you follow step-by-step.

### 2. Why we need complexity analysis
Imagine you write a program that runs instantly for 10 users but takes 5 minutes when 10,000 users log in. Complexity analysis helps us predict how our code scales *before* it crashes production.

### 3. Time Complexity: Big O, Big Ω, Big Θ
- **Big O (O):** Worst-case scenario. "It will take *at most* this much time." (Most commonly used).
- **Big Ω (Omega):** Best-case scenario. "It will take *at least* this much time."
- **Big Θ (Theta):** Exact bound. "It will take *exactly* this much time."

### 4. Common Complexities
| Big O | Name | Example | Scalability |
|-------|------|---------|-------------|
| O(1) | Constant | Accessing array element `arr[0]` | Excellent |
| O(log n) | Logarithmic | Binary search | Great |
| O(n) | Linear | A single `for` loop | Good |
| O(n log n) | Linearithmic | Efficient sorting (Merge, Quick) | Fair |
| O(n²) | Quadratic | Nested `for` loops | Poor |
| O(2ⁿ) | Exponential | Recursive Fibonacci | Terrible |
| O(n!) | Factorial | Generating all permutations | Worst |

### 5. Analyzing Code Patterns
**Sequential Code: O(n)**
```python
for item in arr:
    print(item)
```

**Nested Loops: O(n²)**
```python
for i in arr:
    for j in arr:
        print(i, j)
```

### 6. Space Complexity Basics
Space complexity measures how much extra memory your algorithm needs as the input grows. If you create a new array of size `n`, your space complexity is O(n). If you only use a few variables, it's O(1).

### 7. Why brute force gets TLE on LeetCode
LeetCode typically limits execution time to ~1-2 seconds.
If `n = 10^5`, an O(n²) algorithm takes `10^10` operations. Python does ~`10^7` operations per second. `10^10` takes 1000 seconds -> TLE!
An O(n log n) algorithm takes ~`10^5 * 17 ≈ 1.7 * 10^6` ops, running in a fraction of a second -> Accepted!

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| TLE | Time Limit Exceeded - code ran too slow for the problem constraints. |
| In-place | Modifying the input data structure without using extra space (O(1) space). |
| Asymptotic | Describing limiting behavior (how a function behaves as input goes to infinity). |

---

## 💡 Practice Tips
1. Always drop constants: O(2n) becomes O(n).
2. Always drop non-dominant terms: O(n² + n) becomes O(n²).
3. Be careful with multiple inputs: loops over `n` and `m` give O(n + m) or O(n * m), not O(n²).

---

## 📝 What's Next?
- [ ] I can explain Big O notation to a 5-year-old.
- [ ] I can look at a simple loop and state its complexity.
- [ ] I know why we drop constants in Big O.
