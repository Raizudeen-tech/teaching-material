"""
Phase 12: Graphs Fundamentals - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""

# ==========================================
# Exercise 1: Number of Islands
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/number-of-islands/
#
# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), 
# return the number of islands.
# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
# ==========================================
# Hint: Iterate through the grid. When you see a '1', increment island count and trigger a BFS/DFS to sink the island (mark visited).
def numIslands(grid: list[list[str]]) -> int:
    pass


# ==========================================
# Exercise 2: Flood Fill
# Difficulty: ⭐
# Link: https://leetcode.com/problems/flood-fill/
#
# An image is represented by an m x n integer grid image where image[i][j] represents the pixel value.
# You are also given three integers sr, sc, and color. You should perform a flood fill on the image starting from the pixel image[sr][sc].
# ==========================================
# Hint: Basic DFS/BFS from (sr, sc) replacing the original color with the new color.
def floodFill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    pass


# ==========================================
# Exercise 3: Clone Graph
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/clone-graph/
#
# Return a deep copy (clone) of a graph.
# ==========================================
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

# Hint: Use a hash map to map original nodes to their clones to avoid infinite loops and duplicate clones.
def cloneGraph(node: 'Node') -> 'Node':
    pass


# ==========================================
# Exercise 4: Course Schedule
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/course-schedule/
#
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1.
# You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
# Return true if you can finish all courses. Otherwise, return false.
# ==========================================
# Hint: This is a cycle detection problem in a directed graph. A cycle means you can't finish courses.
def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    pass


# ==========================================
# Exercise 5: Pacific Atlantic Water Flow
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/pacific-atlantic-water-flow/
#
# Return a 2D list of grid coordinates result where result[i] = [ri, ci] denotes that rain water can flow 
# from cell (ri, ci) to both the Pacific and Atlantic oceans. Water flows from strictly higher to lower/equal height.
# ==========================================
# Hint: Work backwards! Start BFS/DFS from the ocean shores and find which cells can flow *up* to those shores.
def pacificAtlantic(heights: list[list[int]]) -> list[list[int]]:
    pass


# ==========================================
# Exercise 6: Rotting Oranges
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/rotting-oranges/
#
# You are given an m x n grid where each cell can have one of three values: 0 (empty), 1 (fresh), or 2 (rotten).
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
# Return the minimum number of minutes that must elapse until no cell has a fresh orange.
# ==========================================
# Hint: Multi-source BFS! Add all initially rotten oranges to a queue at time 0.
def orangesRotting(grid: list[list[int]]) -> int:
    pass


# ==========================================
# Exercise 7: Number of Connected Components in an Undirected Graph
# Difficulty: ⭐⭐
# Link: https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/
#
# You have a graph of n nodes. You are given an integer n and an array edges.
# Return the number of connected components in the graph.
# ==========================================
def countComponents(n: int, edges: list[list[int]]) -> int:
    pass


# ==========================================
# Exercise 8: Implement graph class with BFS and DFS
# Difficulty: ⭐
# Custom problem
#
# Implement an undirected graph class that builds an adjacency list and supports BFS and DFS.
# ==========================================
class Graph:
    def __init__(self):
        self.adj = {} # Use dict/defaultdict
        
    def add_edge(self, u: int, v: int):
        pass
        
    def bfs(self, start: int) -> list[int]:
        pass
        
    def dfs(self, start: int) -> list[int]:
        pass


if __name__ == "__main__":
    print("Testing Exercise 1...")
    grid = [
      ["1","1","0","0","0"],
      ["1","1","0","0","0"],
      ["0","0","1","0","0"],
      ["0","0","0","1","1"]
    ]
    assert numIslands(grid) == 3
    print("Exercise 1 passed!")

    print("Testing Exercise 2...")
    image = [[1,1,1],[1,1,0],[1,0,1]]
    assert floodFill(image, 1, 1, 2) == [[2,2,2],[2,2,0],[2,0,1]]
    print("Exercise 2 passed!")
    
    # Add your own tests for the remaining exercises!
    print("All provided tests passed!")
