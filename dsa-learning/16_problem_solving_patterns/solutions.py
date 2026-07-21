"""
Phase 16: Problem-Solving Patterns & Mock Interviews - Solutions
=================================================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!
"""
import collections
import heapq

# 1. Valid Palindrome
# Time: O(N), Space: O(1)
def isPalindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l, r = l + 1, r - 1
    return True


# 2. 3Sum
# Time: O(N^2), Space: O(1) or O(N) depending on sorting
def threeSum(nums: list[int]) -> list[list[int]]:
    res = []
    nums.sort()
    
    for i, a in enumerate(nums):
        if i > 0 and a == nums[i - 1]:
            continue
            
        l, r = i + 1, len(nums) - 1
        while l < r:
            threeSum = a + nums[l] + nums[r]
            if threeSum > 0:
                r -= 1
            elif threeSum < 0:
                l += 1
            else:
                res.append([a, nums[l], nums[r]])
                l += 1
                while nums[l] == nums[l - 1] and l < r:
                    l += 1
    return res


# 3. Maximum Subarray (Kadane's Algorithm)
# Time: O(N), Space: O(1)
def maxSubArray(nums: list[int]) -> int:
    maxSub = nums[0]
    curSum = 0
    
    for n in nums:
        if curSum < 0:
            curSum = 0
        curSum += n
        maxSub = max(maxSub, curSum)
    return maxSub


# 4. Merge K Sorted Lists
# Time: O(N log K), Space: O(K) where N is total nodes, K is number of lists
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
    # Required for Priority Queue comparison if values are equal
    def __lt__(self, other):
        return self.val < other.val

def mergeKLists(lists: list[ListNode]) -> ListNode:
    minHeap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(minHeap, (lst.val, i, lst))
            
    dummy = ListNode()
    curr = dummy
    
    while minHeap:
        val, i, node = heapq.heappop(minHeap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(minHeap, (node.next.val, i, node.next))
            
    return dummy.next


# 5. Word Ladder
# Time: O(N * M^2) where N is word list len, M is word len
# Space: O(N * M^2)
def ladderLength(beginWord: str, endWord: str, wordList: list[str]) -> int:
    if endWord not in wordList:
        return 0
        
    nei = collections.defaultdict(list)
    wordList.append(beginWord)
    for word in wordList:
        for j in range(len(word)):
            pattern = word[:j] + "*" + word[j+1:]
            nei[pattern].append(word)
            
    visit = set([beginWord])
    q = collections.deque([beginWord])
    res = 1
    
    while q:
        for i in range(len(q)):
            word = q.popleft()
            if word == endWord:
                return res
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j+1:]
                for neiWord in nei[pattern]:
                    if neiWord not in visit:
                        visit.add(neiWord)
                        q.append(neiWord)
        res += 1
    return 0


# 6. Serialize and Deserialize Binary Tree
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Codec:
    # Time: O(N), Space: O(N)
    def serialize(self, root: TreeNode) -> str:
        res = []
        def dfs(node):
            if not node:
                res.append("N")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(res)

    # Time: O(N), Space: O(N)
    def deserialize(self, data: str) -> TreeNode:
        vals = data.split(",")
        self.i = 0
        
        def dfs():
            if vals[self.i] == "N":
                self.i += 1
                return None
            node = TreeNode(int(vals[self.i]))
            self.i += 1
            node.left = dfs()
            node.right = dfs()
            return node
            
        return dfs()


# 7. Longest Palindromic Substring
# Time: O(N^2), Space: O(1)
def longestPalindrome(s: str) -> str:
    res = ""
    resLen = 0
    
    for i in range(len(s)):
        # odd length
        l, r = i, i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r - l + 1) > resLen:
                res = s[l:r+1]
                resLen = r - l + 1
            l -= 1
            r += 1
            
        # even length
        l, r = i, i + 1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r - l + 1) > resLen:
                res = s[l:r+1]
                resLen = r - l + 1
            l -= 1
            r += 1
            
    return res


# 8. Design Twitter
class Twitter:
    def __init__(self):
        self.count = 0
        self.tweetMap = collections.defaultdict(list)  # userId -> list of [count, tweetIds]
        self.followMap = collections.defaultdict(set)  # userId -> set of followeeIds

    # Time: O(1)
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1

    # Time: O(K log K) where K is number of followees
    def getNewsFeed(self, userId: int) -> list[int]:
        res = []
        minHeap = []
        
        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetId = self.tweetMap[followeeId][index]
                minHeap.append([count, tweetId, followeeId, index - 1])
                
        heapq.heapify(minHeap)
        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
        return res

    # Time: O(1)
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    # Time: O(1)
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
