"""
Phase 12: Graphs Fundamentals - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""
from collections import defaultdict, deque

# ==========================================
# Exercise 1: Number of Islands
# ==========================================
# Time Complexity: O(M * N)
# Space Complexity: O(M * N) for the BFS queue in worst case
def numIslands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
        
    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0
    
    def bfs(r, c):
        q = deque([(r, c)])
        visited.add((r, c))
        while q:
            row, col = q.popleft()
            directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (0 <= nr < rows and 0 <= nc < cols and
                    grid[nr][nc] == "1" and (nr, nc) not in visited):
                    q.append((nr, nc))
                    visited.add((nr, nc))
                    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands += 1
                bfs(r, c)
                
    return islands


# ==========================================
# Exercise 2: Flood Fill
# ==========================================
# Time Complexity: O(M * N)
# Space Complexity: O(M * N)
def floodFill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    start_color = image[sr][sc]
    if start_color == color:
        return image
        
    rows, cols = len(image), len(image[0])
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != start_color:
            return
        
        image[r][c] = color
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)
        
    dfs(sr, sc)
    return image


# ==========================================
# Exercise 3: Clone Graph
# ==========================================
# Time Complexity: O(V + E)
# Space Complexity: O(V)
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def cloneGraph(node: 'Node') -> 'Node':
    if not node:
        return None
        
    oldToNew = {}
    
    def dfs(node):
        if node in oldToNew:
            return oldToNew[node]
            
        copy = Node(node.val)
        oldToNew[node] = copy
        for nei in node.neighbors:
            copy.neighbors.append(dfs(nei))
        return copy
        
    return dfs(node)


# ==========================================
# Exercise 4: Course Schedule
# ==========================================
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    preMap = {i: [] for i in range(numCourses)}
    for crs, pre in prerequisites:
        preMap[crs].append(pre)
        
    visitSet = set() # Nodes currently in the DFS path
    
    def dfs(crs):
        if crs in visitSet:
            return False # Cycle detected!
        if preMap[crs] == []:
            return True # No prerequisites, can be completed
            
        visitSet.add(crs)
        for pre in preMap[crs]:
            if not dfs(pre):
                return False
        visitSet.remove(crs)
        preMap[crs] = [] # Optimization: mark as fully processed
        return True
        
    for crs in range(numCourses):
        if not dfs(crs):
            return False
    return True


# ==========================================
# Exercise 5: Pacific Atlantic Water Flow
# ==========================================
# Time Complexity: O(M * N)
# Space Complexity: O(M * N)
def pacificAtlantic(heights: list[list[int]]) -> list[list[int]]:
    rows, cols = len(heights), len(heights[0])
    pac, atl = set(), set()
    
    def dfs(r, c, visit, prevHeight):
        if (r < 0 or r == rows or c < 0 or c == cols or 
            (r, c) in visit or heights[r][c] < prevHeight):
            return
        
        visit.add((r, c))
        dfs(r + 1, c, visit, heights[r][c])
        dfs(r - 1, c, visit, heights[r][c])
        dfs(r, c + 1, visit, heights[r][c])
        dfs(r, c - 1, visit, heights[r][c])
        
    for c in range(cols):
        dfs(0, c, pac, heights[0][c])
        dfs(rows - 1, c, atl, heights[rows - 1][c])
        
    for r in range(rows):
        dfs(r, 0, pac, heights[r][0])
        dfs(r, cols - 1, atl, heights[r][cols - 1])
        
    res = []
    for r in range(rows):
        for c in range(cols):
            if (r, c) in pac and (r, c) in atl:
                res.append([r, c])
    return res


# ==========================================
# Exercise 6: Rotting Oranges
# ==========================================
# Time Complexity: O(M * N)
# Space Complexity: O(M * N)
def orangesRotting(grid: list[list[int]]) -> int:
    q = deque()
    time, fresh = 0, 0
    rows, cols = len(grid), len(grid[0])
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                fresh += 1
            elif grid[r][c] == 2:
                q.append((r, c))
                
    directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
    while q and fresh > 0:
        for i in range(len(q)):
            r, c = q.popleft()
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (row < 0 or row == rows or col < 0 or col == cols or 
                    grid[row][col] != 1):
                    continue
                grid[row][col] = 2
                q.append((row, col))
                fresh -= 1
        time += 1
        
    return time if fresh == 0 else -1


# ==========================================
# Exercise 7: Number of Connected Components
# ==========================================
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
def countComponents(n: int, edges: list[list[int]]) -> int:
    adj = {i: [] for i in range(n)}
    for n1, n2 in edges:
        adj[n1].append(n2)
        adj[n2].append(n1)
        
    visited = set()
    components = 0
    
    def dfs(node):
        for nei in adj[node]:
            if nei not in visited:
                visited.add(nei)
                dfs(nei)
                
    for i in range(n):
        if i not in visited:
            visited.add(i)
            dfs(i)
            components += 1
            
    return components


# ==========================================
# Exercise 8: Implement graph class with BFS and DFS
# ==========================================
# Time Complexity: O(V + E) for traversals
# Space Complexity: O(V + E)
class Graph:
    def __init__(self):
        self.adj = defaultdict(list)
        
    def add_edge(self, u: int, v: int):
        self.adj[u].append(v)
        self.adj[v].append(u)
        
    def bfs(self, start: int) -> list[int]:
        visited = set([start])
        q = deque([start])
        res = []
        
        while q:
            node = q.popleft()
            res.append(node)
            for nei in self.adj[node]:
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)
        return res
        
    def dfs(self, start: int) -> list[int]:
        visited = set()
        res = []
        
        def _dfs(node):
            if node in visited:
                return
            visited.add(node)
            res.append(node)
            for nei in self.adj[node]:
                _dfs(nei)
                
        _dfs(start)
        return res
