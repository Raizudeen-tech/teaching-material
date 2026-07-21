"""
Phase 5: Hash Tables - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

from collections import defaultdict, Counter

print("=== Example 1: Simple Hash Table with Chaining ===")
# Demonstrating how a hash table works internally
class HashTable:
    def __init__(self, size=7):
        self.size = size
        # Create an array of empty lists (buckets for chaining)
        self.table = [[] for _ in range(self.size)]
        
    def _hash(self, key):
        # A very simple hash function
        hash_value = 0
        for char in str(key):
            hash_value += ord(char)
        return hash_value % self.size
        
    def put(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]
        
        # Update if key already exists
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
                
        # Otherwise append to the bucket
        bucket.append((key, value))
        
    def get(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        for k, v in bucket:
            if k == key:
                return v
        return None

ht = HashTable()
ht.put("Rahul", 25)
ht.put("Priya", 24)
ht.put("Amit", 30)
print(f"Rahul's age: {ht.get('Rahul')}")
print(f"Priya's age: {ht.get('Priya')}")
print(f"Internal Table structure (notice the buckets):")
for i, bucket in enumerate(ht.table):
    print(f"Bucket {i}: {bucket}")


print("\n=== Example 2: Frequency Counter Pattern ===")
# Using a dict to count frequencies
def count_frequencies(arr):
    # Method 1: Standard dict
    counts = {}
    for num in arr:
        counts[num] = counts.get(num, 0) + 1
    return counts

nums = [1, 2, 2, 3, 1, 4, 2]
print(f"Array: {nums}")
print(f"Counts (dict): {count_frequencies(nums)}")

# Method 2: Python's built-in Counter
print(f"Counts (Counter): {dict(Counter(nums))}")


print("\n=== Example 3: Two-Sum using Hash Map ===")
# Finding pairs that sum to a target in O(N) time
def two_sum(nums, target):
    seen = {} # map: value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

nums_arr = [2, 7, 11, 15]
target_val = 9
print(f"Array: {nums_arr}, Target: {target_val}")
print(f"Indices: {two_sum(nums_arr, target_val)}")


print("\n=== Example 4: Grouping with defaultdict ===")
# Grouping words by their starting letter
words = ["apple", "banana", "apricot", "blueberry", "cherry"]
grouped = defaultdict(list)

for word in words:
    first_letter = word[0]
    grouped[first_letter].append(word)

print("Grouped Words:")
for letter, word_list in grouped.items():
    print(f"  '{letter}': {word_list}")


print("\n=== Example 5: Set Operations for Deduplication ===")
# Sets provide O(1) lookups and naturally remove duplicates
emails = ["amit@test.com", "priya@test.com", "amit@test.com", "rahul@test.com"]
unique_emails = set(emails)
print(f"Original emails: {emails}")
print(f"Unique emails: {list(unique_emails)}")

# Fast lookup
print(f"Is 'priya@test.com' in unique? {'priya@test.com' in unique_emails}")
