"""
Phase 6: Recursion & Backtracking - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!
"""

# ==========================================
# Exercise 1: Recursive String Reversal
# ==========================================
# Time Complexity: O(N)
# Space Complexity: O(N) for call stack
def reverseString(s):
    if len(s) <= 1:
        return s
    return reverseString(s[1:]) + s[0]

# ==========================================
# Exercise 2: Subsets
# ==========================================
# Time Complexity: O(N * 2^N)
# Space Complexity: O(N) for call stack and current subset path
def subsets(nums):
    result = []
    
    def backtrack(start, current_subset):
        result.append(list(current_subset))
        
        for i in range(start, len(nums)):
            current_subset.append(nums[i])
            backtrack(i + 1, current_subset)
            current_subset.pop()
            
    backtrack(0, [])
    return result

# ==========================================
# Exercise 3: Permutations
# ==========================================
# Time Complexity: O(N * N!)
# Space Complexity: O(N) for call stack and current path
def permute(nums):
    result = []
    
    def backtrack(current_path):
        if len(current_path) == len(nums):
            result.append(list(current_path))
            return
            
        for num in nums:
            if num not in current_path:
                current_path.append(num)
                backtrack(current_path)
                current_path.pop()
                
    backtrack([])
    return result

# ==========================================
# Exercise 4: Combination Sum
# ==========================================
# Time Complexity: O(N^(Target/min(candidates)))
# Space Complexity: O(Target/min(candidates)) for call stack
def combinationSum(candidates, target):
    result = []
    
    def backtrack(start, current_combination, current_sum):
        if current_sum == target:
            result.append(list(current_combination))
            return
        if current_sum > target:
            return
            
        for i in range(start, len(candidates)):
            current_combination.append(candidates[i])
            # Notice we pass 'i' not 'i+1' because we can reuse the same element
            backtrack(i, current_combination, current_sum + candidates[i])
            current_combination.pop()
            
    backtrack(0, [], 0)
    return result

# ==========================================
# Exercise 5: Letter Combinations of a Phone Number
# ==========================================
# Time Complexity: O(4^N * N) where N is length of digits
# Space Complexity: O(N) for call stack
def letterCombinations(digits):
    if not digits:
        return []
        
    phone_map = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
    }
    result = []
    
    def backtrack(index, current_string):
        if len(current_string) == len(digits):
            result.append(current_string)
            return
            
        possible_letters = phone_map[digits[index]]
        for letter in possible_letters:
            backtrack(index + 1, current_string + letter)
            
    backtrack(0, "")
    return result

# ==========================================
# Exercise 6: Generate Parentheses
# ==========================================
# Time Complexity: O(4^N / sqrt(N)) (Catalan Number)
# Space Complexity: O(N) for call stack
def generateParenthesis(n):
    result = []
    
    def backtrack(open_count, close_count, current_string):
        if len(current_string) == 2 * n:
            result.append(current_string)
            return
            
        if open_count < n:
            backtrack(open_count + 1, close_count, current_string + "(")
            
        if close_count < open_count:
            backtrack(open_count, close_count + 1, current_string + ")")
            
    backtrack(0, 0, "")
    return result

# ==========================================
# Exercise 7: Word Search
# ==========================================
# Time Complexity: O(N * M * 4^L) where L is length of word
# Space Complexity: O(L) for call stack
def exist(board, word):
    ROWS, COLS = len(board), len(board[0])
    path = set()
    
    def dfs(r, c, i):
        if i == len(word):
            return True
        if (r < 0 or c < 0 or r >= ROWS or c >= COLS or 
            word[i] != board[r][c] or (r, c) in path):
            return False
            
        path.add((r, c))
        res = (dfs(r + 1, c, i + 1) or
               dfs(r - 1, c, i + 1) or
               dfs(r, c + 1, i + 1) or
               dfs(r, c - 1, i + 1))
        path.remove((r, c))
        return res
        
    for r in range(ROWS):
        for c in range(COLS):
            if dfs(r, c, 0): return True
    return False

# ==========================================
# Exercise 8: N-Queens
# ==========================================
# Time Complexity: O(N!)
# Space Complexity: O(N^2) for board and O(N) for sets
def solveNQueens(n):
    col_set = set()
    pos_diag = set() # (r + c)
    neg_diag = set() # (r - c)
    
    result = []
    board = [["."] * n for _ in range(n)]
    
    def backtrack(r):
        if r == n:
            copy = ["".join(row) for row in board]
            result.append(copy)
            return
            
        for c in range(n):
            if c in col_set or (r + c) in pos_diag or (r - c) in neg_diag:
                continue
                
            # Choose
            col_set.add(c)
            pos_diag.add(r + c)
            neg_diag.add(r - c)
            board[r][c] = "Q"
            
            # Explore
            backtrack(r + 1)
            
            # Unchoose
            col_set.remove(c)
            pos_diag.remove(r + c)
            neg_diag.remove(r - c)
            board[r][c] = "."
            
    backtrack(0)
    return result
