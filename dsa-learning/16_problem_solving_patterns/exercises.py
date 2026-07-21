"""
Phase 16: Problem-Solving Patterns & Mock Interviews - Exercises
=================================================================
These are structured as mock interview sets. Set a timer for 45 minutes
for each set and try to solve both problems, including complexity analysis.
"""

# ==========================================
# Mock Interview Set 1 (45 minutes)
# ==========================================

# 1. Valid Palindrome
# https://leetcode.com/problems/valid-palindrome/
# Difficulty: ⭐ Easy (Time limit: 15 mins)
#
# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters 
# and removing all non-alphanumeric characters, it reads the same forward and backward.
def isPalindrome(s: str) -> bool:
    pass


# 2. 3Sum
# https://leetcode.com/problems/3sum/
# Difficulty: ⭐⭐ Medium (Time limit: 30 mins)
#
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] 
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
def threeSum(nums: list[int]) -> list[list[int]]:
    pass


# ==========================================
# Mock Interview Set 2 (45 minutes)
# ==========================================

# 3. Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# Difficulty: ⭐⭐ Medium (Time limit: 20 mins)
#
# Given an integer array nums, find the subarray with the largest sum, and return its sum.
def maxSubArray(nums: list[int]) -> int:
    pass


# 4. Merge K Sorted Lists
# https://leetcode.com/problems/merge-k-sorted-lists/
# Difficulty: ⭐⭐⭐ Hard (Time limit: 25 mins)
#
# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.
# Merge all the linked-lists into one sorted linked-list and return it.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeKLists(lists: list[ListNode]) -> ListNode:
    pass


# ==========================================
# Mock Interview Set 3 (45 minutes)
# ==========================================

# 5. Word Ladder
# https://leetcode.com/problems/word-ladder/
# Difficulty: ⭐⭐⭐ Hard (Time limit: 25 mins)
#
# A transformation sequence from word beginWord to word endWord using a dictionary wordList 
# is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that every adjacent pair 
# of words differs by a single letter. Return length of shortest transformation sequence.
def ladderLength(beginWord: str, endWord: str, wordList: list[str]) -> int:
    pass


# 6. Serialize and Deserialize Binary Tree
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
# Difficulty: ⭐⭐⭐ Hard (Time limit: 20 mins)
#
# Design an algorithm to serialize and deserialize a binary tree.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Codec:
    def serialize(self, root: TreeNode) -> str:
        pass

    def deserialize(self, data: str) -> TreeNode:
        pass


# ==========================================
# Mock Interview Set 4 (45 minutes)
# ==========================================

# 7. Longest Palindromic Substring
# https://leetcode.com/problems/longest-palindromic-substring/
# Difficulty: ⭐⭐ Medium (Time limit: 20 mins)
#
# Given a string s, return the longest palindromic substring in s.
def longestPalindrome(s: str) -> str:
    pass


# 8. Design Twitter
# https://leetcode.com/problems/design-twitter/
# Difficulty: ⭐⭐ Medium (Time limit: 25 mins)
#
# Design a simplified version of Twitter where users can post tweets, follow/unfollow 
# another user, and is able to see the 10 most recent tweets in the user's news feed.
class Twitter:
    def __init__(self):
        pass

    def postTweet(self, userId: int, tweetId: int) -> None:
        pass

    def getNewsFeed(self, userId: int) -> list[int]:
        pass

    def follow(self, followerId: int, followeeId: int) -> None:
        pass

    def unfollow(self, followerId: int, followeeId: int) -> None:
        pass
