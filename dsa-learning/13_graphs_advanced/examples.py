"""
Phase 13: Graphs Advanced - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""
import heapq
from collections import defaultdict, deque

print("=== Example 1: Dijkstra's Algorithm ===")
# Finds shortest paths from a source to all other nodes (no negative weights)
def dijkstra(graph, start):
    # graph is a dict of {node: [(neighbor, weight)]}
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)] # (distance, node)
    
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        
        # If we found a shorter path already, skip
        if current_dist > distances[current_node]:
            continue
            
        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
                
    return distances

graph1 = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('E', 3)],
    'D': [('F', 11)],
    'E': [('D', 4)],
    'F': []
}
print(f"Shortest paths from A: {dijkstra(graph1, 'A')}")


print("\n=== Example 2: Bellman-Ford Algorithm ===")
# Finds shortest paths, handles negative weights
def bellman_ford(num_vertices, edges, start):
    # edges is a list of (u, v, weight)
    distances = {i: float('inf') for i in range(num_vertices)}
    distances[start] = 0
    
    # Relax all edges V-1 times
    for _ in range(num_vertices - 1):
        for u, v, w in edges:
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w
                
    # Check for negative cycles
    for u, v, w in edges:
        if distances[u] != float('inf') and distances[u] + w < distances[v]:
            print("Graph contains negative weight cycle!")
            return None
            
    return distances

edges = [
    (0, 1, -1), (0, 2, 4),
    (1, 2, 3), (1, 3, 2), (1, 4, 2),
    (3, 2, 5), (3, 1, 1),
    (4, 3, -3)
]
print(f"Shortest paths from 0: {bellman_ford(5, edges, 0)}")


print("\n=== Example 3: Topological Sort (Kahn's Algorithm) ===")
def topological_sort(num_courses, prerequisites):
    adj = defaultdict(list)
    indegree = [0] * num_courses
    
    for dest, src in prerequisites:
        adj[src].append(dest)
        indegree[dest] += 1
        
    q = deque([i for i in range(num_courses) if indegree[i] == 0])
    order = []
    
    while q:
        node = q.popleft()
        order.append(node)
        
        for neighbor in adj[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)
                
    return order if len(order) == num_courses else []

prereqs = [[1,0], [2,0], [3,1], [3,2]]
print(f"Valid course order: {topological_sort(4, prereqs)}")


print("\n=== Example 4: Union-Find (Disjoint Set Union) ===")
class UnionFind:
    def __init__(self, size):
        self.root = [i for i in range(size)]
        self.rank = [1] * size
        
    def find(self, x):
        # Path compression
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]
        
    def union(self, x, y):
        # Union by rank
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] > self.rank[rootY]:
                self.root[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                self.root[rootX] = rootY
            else:
                self.root[rootY] = rootX
                self.rank[rootX] += 1
            return True # Successfully merged
        return False # Already in same set

uf = UnionFind(5)
uf.union(0, 1)
uf.union(1, 2)
uf.union(3, 4)
print(f"Are 0 and 2 connected? {uf.find(0) == uf.find(2)}")
print(f"Are 0 and 3 connected? {uf.find(0) == uf.find(3)}")


print("\n=== Example 5: Minimum Spanning Tree (Kruskal's) ===")
def kruskal_mst(num_vertices, edges):
    # edges is a list of (weight, u, v)
    edges.sort() # Sort by weight
    uf = UnionFind(num_vertices)
    mst = []
    total_cost = 0
    
    for weight, u, v in edges:
        if uf.union(u, v): # If adding this edge doesn't form a cycle
            mst.append((u, v, weight))
            total_cost += weight
            if len(mst) == num_vertices - 1:
                break
                
    return mst, total_cost

graph_edges = [
    (10, 0, 1), (6, 0, 2), (5, 0, 3),
    (15, 1, 3), (4, 2, 3)
]
mst, cost = kruskal_mst(4, graph_edges)
print(f"MST edges: {mst}, Total cost: {cost}")
