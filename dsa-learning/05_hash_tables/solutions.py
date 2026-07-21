"""
Phase 5: Hash Tables - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

from collections import defaultdict, Counter

# ==========================================
# Exercise 1: Two Sum
# ==========================================
# Time Complexity: O(N) where N is number of elements
# Space Complexity: O(N) to store elements in hash map
def twoSum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# ==========================================
# Exercise 2: Valid Anagram
# ==========================================
# Time Complexity: O(N) where N is length of string
# Space Complexity: O(1) since English alphabet is fixed 26 chars, or O(N) for arbitrary chars
def isAnagram(s, t):
    if len(s) != len(t):
        return False
    
    # Can also just use: return Counter(s) == Counter(t)
    count = {}
    for char in s:
        count[char] = count.get(char, 0) + 1
        
    for char in t:
        if char not in count or count[char] == 0:
            return False
        count[char] -= 1
        
    return True

# ==========================================
# Exercise 3: Group Anagrams
# ==========================================
# Time Complexity: O(N * K log K) where N is number of strings, K is max length of a string
# Space Complexity: O(N * K) to store the grouped strings
def groupAnagrams(strs):
    anagram_map = defaultdict(list)
    
    for s in strs:
        # Sort the string to create a common key for anagrams
        sorted_s = "".join(sorted(s))
        anagram_map[sorted_s].append(s)
        
    return list(anagram_map.values())

# ==========================================
# Exercise 4: Top K Frequent Elements
# ==========================================
# Time Complexity: O(N) using bucket sort approach
# Space Complexity: O(N) for counts and buckets
def topKFrequent(nums, k):
    counts = Counter(nums)
    
    # buckets[i] will store a list of numbers that appear i times
    buckets = [[] for _ in range(len(nums) + 1)]
    
    for num, freq in counts.items():
        buckets[freq].append(num)
        
    result = []
    # Traverse buckets from highest frequency to lowest
    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
    return result

# ==========================================
# Exercise 5: Longest Consecutive Sequence
# ==========================================
# Time Complexity: O(N) - we only iterate through sequences once
# Space Complexity: O(N) to store elements in a set
def longestConsecutive(nums):
    num_set = set(nums)
    longest_streak = 0
    
    for num in num_set:
        # Check if it's the start of a sequence
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1
            
            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1
                
            longest_streak = max(longest_streak, current_streak)
            
    return longest_streak

# ==========================================
# Exercise 6: Subarray Sum Equals K
# ==========================================
# Time Complexity: O(N)
# Space Complexity: O(N) to store prefix sums
def subarraySum(nums, k):
    prefix_counts = {0: 1}  # prefix_sum -> count, initialize with 0:1
    current_sum = 0
    total_subarrays = 0
    
    for num in nums:
        current_sum += num
        # If (current_sum - k) exists in our map, it means there is a subarray summing to k
        complement = current_sum - k
        if complement in prefix_counts:
            total_subarrays += prefix_counts[complement]
            
        # Add current sum to map
        prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1
        
    return total_subarrays

# ==========================================
# Exercise 7: First Unique Character in a String
# ==========================================
# Time Complexity: O(N) 
# Space Complexity: O(1) max 26 characters
def firstUniqChar(s):
    counts = Counter(s)
    
    for i, char in enumerate(s):
        if counts[char] == 1:
            return i
            
    return -1

# ==========================================
# Exercise 8: Custom Hash Set implementation
# ==========================================
class MyHashSet:
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]
        
    def _hash(self, key):
        return key % self.size

    def add(self, key: int) -> None:
        idx = self._hash(key)
        if key not in self.buckets[idx]:
            self.buckets[idx].append(key)

    def remove(self, key: int) -> None:
        idx = self._hash(key)
        if key in self.buckets[idx]:
            self.buckets[idx].remove(key)

    def contains(self, key: int) -> bool:
        idx = self._hash(key)
        return key in self.buckets[idx]
