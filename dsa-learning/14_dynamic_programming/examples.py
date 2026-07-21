"""
Phase 14: Dynamic Programming - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

print("=== Example 1: Fibonacci Progression ===")
# 1. Recursive (O(2^n))
def fib_recursive(n):
    if n <= 1: return n
    return fib_recursive(n-1) + fib_recursive(n-2)

# 2. Memoized / Top-Down (O(n) time, O(n) space)
def fib_memo(n, memo={}):
    if n in memo: return memo[n]
    if n <= 1: return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

# 3. Tabulated / Bottom-Up (O(n) time, O(n) space)
def fib_tab(n):
    if n <= 1: return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# 4. Space Optimized (O(n) time, O(1) space)
def fib_opt(n):
    if n <= 1: return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    return prev1

print(f"Fibonacci(10) optimized: {fib_opt(10)}")


print("\n=== Example 2: Coin Change ===")
# Minimum coins to make amount
def coin_change_bottom_up(coins, amount):
    # dp[i] = min coins to make amount i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0:
                dp[a] = min(dp[a], 1 + dp[a - c])
                
    return dp[amount] if dp[amount] != float('inf') else -1

print(f"Min coins for amount 11 using [1,2,5]: {coin_change_bottom_up([1,2,5], 11)}")


print("\n=== Example 3: 0/1 Knapsack ===")
def knapsack(weights, values, capacity):
    n = len(weights)
    # dp[i][w] = max value using first i items and capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                # Include item or exclude it
                dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
                
    return dp[n][capacity]

w = [1, 3, 4, 5]
v = [1, 4, 5, 7]
print(f"Max Knapsack value (cap 7): {knapsack(w, v, 7)}")


print("\n=== Example 4: Longest Common Subsequence (LCS) ===")
def lcs(text1, text2):
    # dp[i][j] = LCS of text1[i:] and text2[j:]
    dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]

    for i in range(len(text1) - 1, -1, -1):
        for j in range(len(text2) - 1, -1, -1):
            if text1[i] == text2[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])

    return dp[0][0]

print(f"LCS of 'abcde' and 'ace': {lcs('abcde', 'ace')}")


print("\n=== Example 5: Longest Increasing Subsequence (LIS) ===")
def lengthOfLIS(nums):
    # dp[i] = length of LIS ending at index i
    dp = [1] * len(nums)
    
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], 1 + dp[j])
                
    return max(dp)

print(f"LIS of [10,9,2,5,3,7,101,18]: {lengthOfLIS([10,9,2,5,3,7,101,18])}")
