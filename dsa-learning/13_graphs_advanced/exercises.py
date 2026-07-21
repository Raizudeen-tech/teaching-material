"""
Phase 13: Graphs Advanced - Exercises
==================================
Complete each exercise by replacing the 'pass' statements
and '...' placeholders with your own code.

Test your solutions by running this file:
    python exercises.py

Difficulty: ⭐ = Easy, ⭐⭐ = Medium, ⭐⭐⭐ = Challenging
"""
import heapq
from collections import defaultdict, deque

# ==========================================
# 1. Network Delay Time (LeetCode #743)
# ==========================================
# Link: https://leetcode.com/problems/network-delay-time/
# You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (u_i, v_i, w_i), where u_i is the source node, v_i is the target node, and w_i is the time it takes for a signal to travel from source to target.
# We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.
# 
# Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2 -> Output: 2
#
# Hint: This is exactly what Dijkstra's algorithm solves. Find the max of all shortest paths from k.
def networkDelayTime(times, n, k):
    pass

# ==========================================
# 2. Cheapest Flights Within K Stops (LeetCode #787)
# ==========================================
# Link: https://leetcode.com/problems/cheapest-flights-within-k-stops/
# There are n cities connected by some number of flights. You are given an array flights where flights[i] = [from_i, to_i, price_i] indicates that there is a flight from city from_i to city to_i with cost price_i.
# You are also given three integers src, dst, and k, return the cheapest price from src to dst with at most k stops. If there is no such route, return -1.
#
# Input: n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1 -> Output: 700
#
# Hint: You can use a modified Dijkstra's or Bellman-Ford (k+1 iterations).
def findCheapestPrice(n, flights, src, dst, k):
    pass

# ==========================================
# 3. Course Schedule II (LeetCode #210)
# ==========================================
# Link: https://leetcode.com/problems/course-schedule-ii/
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [a_i, b_i] indicates that you must take course b_i first if you want to take course a_i.
# Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible to finish all courses, return an empty array.
#
# Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]] -> Output: [0,2,1,3] or [0,1,2,3]
#
# Hint: Topological Sort! Kahn's algorithm with in-degrees is perfect here.
def findOrder(numCourses, prerequisites):
    pass

# ==========================================
# 4. Redundant Connection (LeetCode #684)
# ==========================================
# Link: https://leetcode.com/problems/redundant-connection/
# In this problem, a tree is an undirected graph that is connected and has no cycles.
# You are given a graph that started as a tree with n nodes labeled from 1 to n, with one additional edge added. The added edge has two different vertices chosen from 1 to n, and was not an edge that already existed.
# Return an edge that can be removed so that the resulting graph is a tree of n nodes. If there are multiple answers, return the answer that occurs last in the input.
#
# Input: edges = [[1,2],[1,3],[2,3]] -> Output: [2,3]
#
# Hint: Use Union-Find. When you process an edge where both nodes are already in the same set, that edge is redundant.
def findRedundantConnection(edges):
    pass

# ==========================================
# 5. Accounts Merge (LeetCode #721)
# ==========================================
# Link: https://leetcode.com/problems/accounts-merge/
# Given a list of accounts where each element accounts[i] is a list of strings, where the first element accounts[i][0] is a name, and the rest of the elements are emails representing emails of the account.
# Merge these accounts. Two accounts definitely belong to the same person if there is some common email to both accounts. After merging, return the accounts in the format: the first element is the name, and the rest are emails in sorted order.
#
# Hint: Treat emails as nodes and use Union-Find to group them. Keep a mapping from email to name.
def accountsMerge(accounts):
    pass

# ==========================================
# 6. Min Cost to Connect All Points (LeetCode #1584)
# ==========================================
# Link: https://leetcode.com/problems/min-cost-to-connect-all-points/
# You are given an array points representing integer coordinates of some points on a 2D-plane, where points[i] = [x_i, y_i].
# The cost of connecting two points [x_i, y_i] and [x_j, y_j] is the manhattan distance between them: |x_i - x_j| + |y_i - y_j|, where |val| denotes the absolute value of val.
# Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.
#
# Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]] -> Output: 20
#
# Hint: This asks for the Minimum Spanning Tree (MST). Kruskal's or Prim's will work.
def minCostConnectPoints(points):
    pass

# ==========================================
# 7. Custom: Implement Dijkstra from scratch ⭐⭐
# ==========================================
# Complete the function to return the shortest path DISTANCE from start to target.
# graph is represented as adjacency list: {node: [(neighbor, weight)]}
def shortestPath(graph, start, target):
    pass

# ==========================================
# 8. Custom: Implement Union-Find from scratch ⭐⭐
# ==========================================
# Complete the Union-Find class with path compression and union by rank.
class CustomUnionFind:
    def __init__(self, n):
        pass
        
    def find(self, x):
        pass
        
    def union(self, x, y):
        pass

if __name__ == "__main__":
    print("Run tests for your functions here!")
