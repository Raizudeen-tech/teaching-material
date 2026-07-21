# Phase 14: Dynamic Programming

Welcome to Dynamic Programming (DP)! This is often considered the most intimidating topic in Data Structures and Algorithms, but it's really just a smart way to solve problems by breaking them down and remembering past results.

---

## 🎯 What You'll Learn
- The core principles of Dynamic Programming (Overlapping Subproblems & Optimal Substructure)
- Top-Down (Memoization) vs Bottom-Up (Tabulation) approaches
- Common 1D DP patterns (House Robber, Coin Change)
- Common 2D DP patterns (Unique Paths, Edit Distance)
- The famous 0/1 Knapsack problem
- Longest Increasing Subsequence (LIS)
- A 5-step framework to crack ANY DP problem

---

## 📚 Key Concepts

### 1. What is Dynamic Programming?
DP is simply **recursion + remembering**. If you have a problem that can be broken down into smaller subproblems, and those subproblems overlap (they are solved multiple times), DP saves the day by caching the results.

> 💡 **Analogy:** If I ask you what 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 is, you might count and say 8. If I add "+ 1" to the end and ask again, you don't count from the start. You just say 9 because you **remembered** the previous result (8) and added 1 to it. That's DP!

### 2. Memoization vs Tabulation
- **Memoization (Top-Down):** Start from the main problem, break it down using recursion, and cache the answers in a hash map or array.
- **Tabulation (Bottom-Up):** Start from the smallest subproblems (base cases) and iteratively build up to the main problem using an array/table.

### 3. Common DP Patterns

#### 1D DP
Often used when the state depends on just one variable (like an index).
- **Fibonacci / Climbing Stairs:** The current state depends on the previous two states. `dp[i] = dp[i-1] + dp[i-2]`
- **House Robber:** Choose to include current element or skip it. `dp[i] = max(dp[i-1], arr[i] + dp[i-2])`

#### 2D DP
Used when state depends on two variables (like two strings or a grid).
- **Unique Paths:** Moving right or down. `dp[r][c] = dp[r-1][c] + dp[r][c-1]`
- **Longest Common Subsequence:** Comparing two strings. 

#### The Knapsack Problem
You have a bag with weight capacity W and items with given weights and values. Maximize the value without exceeding capacity.
- **0/1 Knapsack:** You can either take an item or leave it.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **State** | The variables needed to uniquely identify a subproblem (e.g., current index). |
| **Transition / Recurrence Relation** | The formula that relates the current state to smaller subproblems. |
| **Base Case** | The smallest subproblem that can be solved without further breakdown. |
| **Space Optimization** | Reducing a 2D array to 1D, or a 1D array to just a few variables if we only need recent states. |

---

## 💡 The 5-Step DP Framework
Whenever you face a DP problem, go through these steps:
1. **Define the state:** What variables do I need to represent a subproblem? (e.g., `dp(i)` = max profit up to day `i`)
2. **Find the recurrence relation:** How does `dp(i)` relate to `dp(i-1)`?
3. **Identify base cases:** What are the starting values? (e.g., `dp(0) = 0`)
4. **Determine computation order:** For bottom-up, do we loop left to right?
5. **Optimize space (optional):** Do I really need the whole array, or just the last two values?

---

## 📝 What's Next?
You should be able to:
- [ ] Identify if a problem can be solved using DP.
- [ ] Convert a recursive solution to a memoized solution.
- [ ] Convert a memoized solution to a tabulated solution.
- [ ] Optimize the space complexity of tabulation where possible.
