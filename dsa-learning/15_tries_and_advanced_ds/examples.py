"""
Phase 15: Tries & Advanced Data Structures - Examples
=====================================================
Run this file to see all examples in action:
    python examples.py
"""

# ==========================================
# Example 1: Basic Trie Implementation
# ==========================================
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end_of_word = True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end_of_word

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True

print("=== Example 1: Basic Trie ===")
trie = Trie()
trie.insert("apple")
print("Search 'apple':", trie.search("apple"))   # True
print("Search 'app':", trie.search("app"))       # False
print("Starts with 'app':", trie.startsWith("app")) # True


# ==========================================
# Example 2: Autocomplete System
# ==========================================
class AutocompleteTrie(Trie):
    def _find_words_from_node(self, node, prefix, results):
        if node.is_end_of_word:
            results.append(prefix)
        for char, child_node in node.children.items():
            self._find_words_from_node(child_node, prefix + char, results)
            
    def get_words_with_prefix(self, prefix: str):
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return []
            curr = curr.children[char]
            
        results = []
        self._find_words_from_node(curr, prefix, results)
        return results

print("\n=== Example 2: Autocomplete ===")
auto_trie = AutocompleteTrie()
words = ["cat", "car", "cart", "dog", "dove"]
for w in words:
    auto_trie.insert(w)
print("Words starting with 'ca':", auto_trie.get_words_with_prefix("ca"))


# ==========================================
# Example 3: Segment Tree (Range Sum)
# ==========================================
class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (2 * self.n)
        # Build the tree
        for i in range(self.n):
            self.tree[self.n + i] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        # set value at position index
        index += self.n
        self.tree[index] = value
        while index > 1:
            index //= 2
            self.tree[index] = self.tree[2 * index] + self.tree[2 * index + 1]

    def range_query(self, left, right):
        # sum on interval [left, right)
        left += self.n
        right += self.n
        res = 0
        while left < right:
            if left % 2 == 1:
                res += self.tree[left]
                left += 1
            if right % 2 == 1:
                right -= 1
                res += self.tree[right]
            left //= 2
            right //= 2
        return res

print("\n=== Example 3: Segment Tree ===")
arr = [1, 2, 3, 4, 5]
seg_tree = SegmentTree(arr)
print("Sum of arr[1:4] (2+3+4):", seg_tree.range_query(1, 4))
seg_tree.update(2, 10) # arr becomes [1, 2, 10, 4, 5]
print("Sum of arr[1:4] after update:", seg_tree.range_query(1, 4))
