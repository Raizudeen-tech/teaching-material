"""
Phase 6: Recursion & Backtracking - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# Exercise 1: Recursive String Reversal (Warmup)
# Difficulty: ⭐
# ==========================================
# Write a recursive function to reverse a string.
# (Do not use Python's built-in reverse or slicing[::-1])
#
# Input: "hello" -> Output: "olleh"
#
# Hint: Reverse of "hello" is reverse("ello") + "h"
def reverseString(s):
    pass

# ==========================================
# Exercise 2: Subsets
# https://leetcode.com/problems/subsets/
# Difficulty: ⭐⭐
# ==========================================
# Given an integer array nums of unique elements, return all possible subsets (the power set).
# The solution set must not contain duplicate subsets.
#
# Input: nums = [1,2,3]
# Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
#
# Hint: Use the backtrack template: append to subset, recurse, pop from subset.
def subsets(nums):
    pass

# ==========================================
# Exercise 3: Permutations
# https://leetcode.com/problems/permutations/
# Difficulty: ⭐⭐
# ==========================================
# Given an array nums of distinct integers, return all the possible permutations.
#
# Input: nums = [1,2,3]
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
#
# Hint: Iterate through all numbers. Skip if the number is already in your current permutation path.
def permute(nums):
    pass

# ==========================================
# Exercise 4: Combination Sum
# https://leetcode.com/problems/combination-sum/
# Difficulty: ⭐⭐
# ==========================================
# Given an array of distinct integers candidates and a target integer target, 
# return a list of all unique combinations where the chosen numbers sum to target.
# You may choose the same number an unlimited number of times.
#
# Input: candidates = [2,3,6,7], target = 7
# Output: [[2,2,3],[7]]
#
# Hint: Similar to subsets, but allow choosing the current number again (don't increment start index)
def combinationSum(candidates, target):
    pass

# ==========================================
# Exercise 5: Letter Combinations of a Phone Number
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/
# Difficulty: ⭐⭐
# ==========================================
# Given a string containing digits from 2-9 inclusive, return all possible letter combinations 
# that the number could represent. (Mapping is standard phone keypad).
#
# Input: digits = "23"
# Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
#
# Hint: Create a mapping of digit to letters, then backtrack through the digits string.
def letterCombinations(digits):
    pass

# ==========================================
# Exercise 6: Generate Parentheses
# https://leetcode.com/problems/generate-parentheses/
# Difficulty: ⭐⭐
# ==========================================
# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
#
# Input: n = 3
# Output: ["((()))","(()())","(())()","()(())","()()()"]
#
# Hint: Keep track of open and close counts. You can add '(' if open < n. You can add ')' if close < open.
def generateParenthesis(n):
    pass

# ==========================================
# Exercise 7: Word Search
# https://leetcode.com/problems/word-search/
# Difficulty: ⭐⭐
# ==========================================
# Given an m x n grid of characters board and a string word, return true if word exists in the grid.
# The word can be constructed from letters of sequentially adjacent cells (horizontal/vertical).
#
# Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
# Output: true
#
# Hint: Iterate through matrix. If you find first letter, start DFS tracking visited cells. Backtrack if dead end.
def exist(board, word):
    pass

# ==========================================
# Exercise 8: N-Queens
# https://leetcode.com/problems/n-queens/
# Difficulty: ⭐⭐⭐
# ==========================================
# The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.
# Return all distinct solutions.
#
# Input: n = 4
# Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
#
# Hint: Keep track of occupied columns and both diagonals (using sets for O(1) lookup).
def solveNQueens(n):
    pass

if __name__ == "__main__":
    print("Testing String Reversal:", reverseString("hello") == "olleh")
    # Add more test cases
