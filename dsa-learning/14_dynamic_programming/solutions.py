"""
Phase 14: Dynamic Programming - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!
"""

# 1. Climbing Stairs (#70)
# Time: O(n), Space: O(1)
def climbStairs(n):
    if n <= 2: return n
    one, two = 1, 2
    for i in range(n - 2):
        temp = one + two
        one = two
        two = temp
    return two

# 2. House Robber (#198)
# Time: O(n), Space: O(1)
def rob(nums):
    rob1, rob2 = 0, 0
    for n in nums:
        temp = max(n + rob1, rob2)
        rob1 = rob2
        rob2 = temp
    return rob2

# 3. Coin Change (#322)
# Time: O(amount * len(coins)), Space: O(amount)
def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0:
                dp[a] = min(dp[a], 1 + dp[a - c])
    return dp[amount] if dp[amount] != float('inf') else -1

# 4. Longest Increasing Subsequence (#300)
# Time: O(n^2), Space: O(n)  [Note: O(n log n) solution exists with binary search]
def lengthOfLIS(nums):
    LIS = [1] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        for j in range(i + 1, len(nums)):
            if nums[i] < nums[j]:
                LIS[i] = max(LIS[i], 1 + LIS[j])
    return max(LIS)

# 5. Unique Paths (#62)
# Time: O(m * n), Space: O(n)
def uniquePaths(m, n):
    row = [1] * n
    for i in range(m - 1):
        newRow = [1] * n
        for j in range(n - 2, -1, -1):
            newRow[j] = newRow[j + 1] + row[j]
        row = newRow
    return row[0]

# 6. Longest Common Subsequence (#1143)
# Time: O(m * n), Space: O(m * n)
def longestCommonSubsequence(text1, text2):
    dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
    for i in range(len(text1) - 1, -1, -1):
        for j in range(len(text2) - 1, -1, -1):
            if text1[i] == text2[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])
    return dp[0][0]

# 7. Word Break (#139)
# Time: O(n^2 * m) where m is max word length, Space: O(n)
def wordBreak(s, wordDict):
    dp = [False] * (len(s) + 1)
    dp[len(s)] = True
    for i in range(len(s) - 1, -1, -1):
        for w in wordDict:
            if (i + len(w)) <= len(s) and s[i : i + len(w)] == w:
                dp[i] = dp[i + len(w)]
            if dp[i]:
                break
    return dp[0]

# 8. Edit Distance (#72)
# Time: O(m * n), Space: O(m * n)
def minDistance(word1, word2):
    cache = [[float("inf")] * (len(word2) + 1) for i in range(len(word1) + 1)]
    for j in range(len(word2) + 1):
        cache[len(word1)][j] = len(word2) - j
    for i in range(len(word1) + 1):
        cache[i][len(word2)] = len(word1) - i

    for i in range(len(word1) - 1, -1, -1):
        for j in range(len(word2) - 1, -1, -1):
            if word1[i] == word2[j]:
                cache[i][j] = cache[i + 1][j + 1]
            else:
                cache[i][j] = 1 + min(cache[i + 1][j], cache[i][j + 1], cache[i + 1][j + 1])
    return cache[0][0]

# 9. Partition Equal Subset Sum (#416)
# Time: O(n * sum), Space: O(sum)
def canPartition(nums):
    if sum(nums) % 2: return False
    dp = set()
    dp.add(0)
    target = sum(nums) // 2
    for i in range(len(nums) - 1, -1, -1):
        nextDP = set()
        for t in dp:
            if (t + nums[i]) == target:
                return True
            nextDP.add(t + nums[i])
            nextDP.add(t)
        dp = nextDP
    return True

# 10. Decode Ways (#91)
# Time: O(n), Space: O(1)
def numDecodings(s):
    dp = {len(s): 1}
    for i in range(len(s) - 1, -1, -1):
        if s[i] == "0":
            dp[i] = 0
        else:
            dp[i] = dp[i + 1]
        
        if (i + 1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i + 1] in "0123456")):
            dp[i] += dp[i + 2]
    return dp[0]
