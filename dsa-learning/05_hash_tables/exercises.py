"""
Phase 5: Hash Tables - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# Exercise 1: Two Sum
# https://leetcode.com/problems/two-sum/
# Difficulty: ⭐
# ==========================================
# Given an array of integers nums and an integer target, return indices of the 
# two numbers such that they add up to target.
#
# Input: nums = [3,2,4], target = 6 -> Output: [1,2]
# Input: nums = [3,3], target = 6 -> Output: [0,1]
#
# Hint: Use a dictionary to store the complement (target - num) and its index as you iterate.
def twoSum(nums, target):
    pass

# ==========================================
# Exercise 2: Valid Anagram
# https://leetcode.com/problems/valid-anagram/
# Difficulty: ⭐
# ==========================================
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
#
# Input: s = "anagram", t = "nagaram" -> Output: True
# Input: s = "rat", t = "car" -> Output: False
#
# Hint: Count the frequency of characters in both strings and compare them.
def isAnagram(s, t):
    pass

# ==========================================
# Exercise 3: Group Anagrams
# https://leetcode.com/problems/group-anagrams/
# Difficulty: ⭐⭐
# ==========================================
# Given an array of strings strs, group the anagrams together. 
# You can return the answer in any order.
#
# Input: strs = ["eat","tea","tan","ate","nat","bat"]
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
#
# Hint: What common characteristic do anagrams share? Try sorting each string to use as a key.
def groupAnagrams(strs):
    pass

# ==========================================
# Exercise 4: Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# Difficulty: ⭐⭐
# ==========================================
# Given an integer array nums and an integer k, return the k most frequent elements.
#
# Input: nums = [1,1,1,2,2,3], k = 2 -> Output: [1,2]
#
# Hint: Count frequencies first. Then you can use sorting or bucket sort strategy.
def topKFrequent(nums, k):
    pass

# ==========================================
# Exercise 5: Longest Consecutive Sequence
# https://leetcode.com/problems/longest-consecutive-sequence/
# Difficulty: ⭐⭐
# ==========================================
# Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.
# Must run in O(n) time.
#
# Input: nums = [100,4,200,1,3,2] -> Output: 4
# Explanation: The longest consecutive elements sequence is [1, 2, 3, 4].
#
# Hint: Convert nums to a set. Only start counting a sequence if the number is the start (i.e., num - 1 is not in set).
def longestConsecutive(nums):
    pass

# ==========================================
# Exercise 6: Subarray Sum Equals K
# https://leetcode.com/problems/subarray-sum-equals-k/
# Difficulty: ⭐⭐
# ==========================================
# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.
#
# Input: nums = [1,1,1], k = 2 -> Output: 2
# Input: nums = [1,2,3], k = 3 -> Output: 2
#
# Hint: Use a prefix sum approach combined with a hash map to store frequencies of prefix sums.
def subarraySum(nums, k):
    pass

# ==========================================
# Exercise 7: First Unique Character in a String (Custom Warmup)
# Difficulty: ⭐
# ==========================================
# Given a string s, find the first non-repeating character in it and return its index. 
# If it does not exist, return -1.
#
# Input: s = "leetcode" -> Output: 0
# Input: s = "loveleetcode" -> Output: 2
def firstUniqChar(s):
    pass

# ==========================================
# Exercise 8: Custom Hash Set implementation
# Difficulty: ⭐⭐
# ==========================================
# Design a HashSet without using any built-in hash table libraries.
# Implement:
# - add(key): Inserts value key into the HashSet.
# - contains(key): Returns whether the value key exists in the HashSet or not.
# - remove(key): Removes the value key in the HashSet. If key does not exist, do nothing.
#
# Hint: Use an array of lists for chaining, similar to the examples.py hash table.
class MyHashSet:
    def __init__(self):
        pass

    def add(self, key: int) -> None:
        pass

    def remove(self, key: int) -> None:
        pass

    def contains(self, key: int) -> bool:
        pass

if __name__ == "__main__":
    print("Testing Two Sum:", twoSum([3,2,4], 6) == [1,2] or twoSum([3,2,4], 6) == [2,1])
    print("Testing Valid Anagram:", isAnagram("anagram", "nagaram") == True)
    # Add more test assertions here
