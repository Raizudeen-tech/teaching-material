"""
Phase 15: Tries & Advanced Data Structures - Solutions
========================================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!
"""

# 1. Implement Trie (Prefix Tree)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class Trie:
    # Space Complexity: O(N * L) where N is number of words, L is max length
    def __init__(self):
        self.root = TrieNode()

    # Time Complexity: O(L)
    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True

    # Time Complexity: O(L)
    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.is_word

    # Time Complexity: O(L)
    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return True


# 2. Design Add and Search Words Data Structure
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    # Time Complexity: O(L)
    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True

    # Time Complexity: O(26^M) in worst case (M is number of dots)
    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return node.is_word
            
            if word[i] == '.':
                for child in node.children.values():
                    if dfs(child, i + 1):
                        return True
                return False
            else:
                if word[i] not in node.children:
                    return False
                return dfs(node.children[word[i]], i + 1)
        
        return dfs(self.root, 0)


# 3. Word Search II
def findWords(board: list[list[str]], words: list[str]) -> list[str]:
    # Build Trie
    root = TrieNode()
    for word in words:
        curr = root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True
        
    ROWS, COLS = len(board), len(board[0])
    res = set()
    visited = set()
    
    def dfs(r, c, node, word):
        if r < 0 or c < 0 or r == ROWS or c == COLS or (r, c) in visited or board[r][c] not in node.children:
            return
        
        visited.add((r, c))
        node = node.children[board[r][c]]
        word += board[r][c]
        if node.is_word:
            res.add(word)
            
        dfs(r + 1, c, node, word)
        dfs(r - 1, c, node, word)
        dfs(r, c + 1, node, word)
        dfs(r, c - 1, node, word)
        
        visited.remove((r, c))
        
    for r in range(ROWS):
        for c in range(COLS):
            dfs(r, c, root, "")
            
    return list(res)


# 4. Replace Words
def replaceWords(dictionary: list[str], sentence: str) -> str:
    root = TrieNode()
    for word in dictionary:
        curr = root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True
        
    def find_root(word):
        curr = root
        res = ""
        for c in word:
            if c not in curr.children:
                break
            res += c
            curr = curr.children[c]
            if curr.is_word:
                return res
        return word
        
    words = sentence.split()
    return " ".join([find_root(w) for w in words])


# 5. Longest Word in Dictionary
def longestWord(words: list[str]) -> str:
    words.sort()
    word_set = set([""])
    res = ""
    
    for word in words:
        if word[:-1] in word_set:
            word_set.add(word)
            if len(word) > len(res):
                res = word
    return res


# 6. Custom: Build an Autocomplete System
def autocomplete(words: list[str], prefix: str) -> list[str]:
    trie = Trie()
    for word in words:
        trie.insert(word)
        
    curr = trie.root
    for char in prefix:
        if char not in curr.children:
            return []
        curr = curr.children[char]
        
    results = []
    def dfs(node, path):
        if node.is_word:
            results.append(path)
        for char, child in node.children.items():
            dfs(child, path + char)
            
    dfs(curr, prefix)
    return results


# 7. Custom: Implement a basic Segment Tree
class SegmentTreeCustom:
    def __init__(self, arr: list[int]):
        self.n = len(arr)
        self.tree = [0] * (2 * self.n)
        for i in range(self.n):
            self.tree[self.n + i] = arr[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]
            
    def update(self, index: int, val: int) -> None:
        index += self.n
        self.tree[index] = val
        while index > 1:
            index //= 2
            self.tree[index] = self.tree[2 * index] + self.tree[2 * index + 1]
            
    def query(self, left: int, right: int) -> int:
        left += self.n
        right += self.n + 1 # +1 to make it inclusive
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
