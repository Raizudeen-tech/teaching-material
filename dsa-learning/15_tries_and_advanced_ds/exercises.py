"""
Phase 15: Tries & Advanced Data Structures - Exercises
========================================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# 1. Implement Trie (Prefix Tree)
# ==========================================
# https://leetcode.com/problems/implement-trie-prefix-tree/
# Difficulty: ⭐⭐
#
# A trie (pronounced as "try") or prefix tree is a tree data structure used to 
# efficiently store and retrieve keys in a dataset of strings.
#
# Hint: Use a dictionary for children and a boolean for is_end_of_word.
class Trie:
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def startsWith(self, prefix: str) -> bool:
        pass


# ==========================================
# 2. Design Add and Search Words Data Structure
# ==========================================
# https://leetcode.com/problems/design-add-and-search-words-data-structure/
# Difficulty: ⭐⭐
#
# Design a data structure that supports adding new words and finding if a string matches any previously added string.
# A word may contain dots '.' where a dot can be matched with any letter.
#
# Hint: Use DFS for the search function when you encounter a '.'.
class WordDictionary:
    def __init__(self):
        pass

    def addWord(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass


# ==========================================
# 3. Word Search II
# ==========================================
# https://leetcode.com/problems/word-search-ii/
# Difficulty: ⭐⭐⭐
#
# Given an m x n board of characters and a list of strings words, return all words on the board.
#
# Hint: Build a Trie from the words list, then run DFS from every cell on the board.
def findWords(board: list[list[str]], words: list[str]) -> list[str]:
    pass


# ==========================================
# 4. Replace Words
# ==========================================
# https://leetcode.com/problems/replace-words/
# Difficulty: ⭐⭐
#
# Given a dictionary consisting of roots and a sentence, replace all the successors in the sentence with the root forming it.
def replaceWords(dictionary: list[str], sentence: str) -> str:
    pass


# ==========================================
# 5. Longest Word in Dictionary
# ==========================================
# https://leetcode.com/problems/longest-word-in-dictionary/
# Difficulty: ⭐⭐
#
# Given an array of strings words representing an English Dictionary, return the longest word in words that can be built one character at a time by other words in words.
def longestWord(words: list[str]) -> str:
    pass


# ==========================================
# 6. Custom: Build an Autocomplete System
# ==========================================
# Difficulty: ⭐⭐
# Implement a function that returns all words in a trie that start with a given prefix.
def autocomplete(words: list[str], prefix: str) -> list[str]:
    pass


# ==========================================
# 7. Custom: Implement a basic Segment Tree
# ==========================================
# Difficulty: ⭐⭐⭐
# Implement a segment tree that supports range sum queries and point updates.
class SegmentTreeCustom:
    def __init__(self, arr: list[int]):
        pass
        
    def update(self, index: int, val: int) -> None:
        pass
        
    def query(self, left: int, right: int) -> int:
        pass
