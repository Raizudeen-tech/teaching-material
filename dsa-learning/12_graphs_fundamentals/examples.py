"""
Phase 12: Graphs Fundamentals - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""
from collections import defaultdict, deque

print("=== Example 1: Building Graphs from Edge Lists ===")
edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
# Build Adjacency List
adj_list = defaultdict(list)
for u, v in edges:
    adj_list[u].append(v)
    adj_list[v].append(u) # For undirected graph
print("Adjacency List:", dict(adj_list))

# Build Adjacency Matrix
V = 4 # Number of vertices
adj_matrix = [[0] * V for _ in range(V)]
for u, v in edges:
    adj_matrix[u][v] = 1
    adj_matrix[v][u] = 1
print("Adjacency Matrix:")
for row in adj_matrix:
    print(row)


print("\n=== Example 2: BFS Implementation ===")
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    traversal = []
    while queue:
        node = queue.popleft()
        traversal.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return traversal

print("BFS traversal starting from node 0:", bfs(adj_list, 0))


print("\n=== Example 3: DFS Implementation (Recursive) ===")
def dfs(graph, node, visited, traversal):
    if node in visited:
        return
    visited.add(node)
    traversal.append(node)
    
    for neighbor in graph[node]:
        dfs(graph, neighbor, visited, traversal)

visited_dfs = set()
traversal_dfs = []
dfs(adj_list, 0, visited_dfs, traversal_dfs)
print("DFS traversal starting from node 0:", traversal_dfs)


print("\n=== Example 4: Connected Components ===")
# Graph with multiple disconnected components
components_edges = [[1, 2], [2, 3], [4, 5]]
comp_graph = defaultdict(list)
for u, v in components_edges:
    comp_graph[u].append(v)
    comp_graph[v].append(u)
# Nodes are 1, 2, 3, 4, 5, 6 (6 is isolated)
all_nodes = [1, 2, 3, 4, 5, 6]

visited = set()
components = 0
for node in all_nodes:
    if node not in visited:
        components += 1
        # Launch a BFS/DFS to mark all connected nodes as visited
        queue = deque([node])
        visited.add(node)
        while queue:
            curr = queue.popleft()
            for neighbor in comp_graph[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
print(f"Number of connected components: {components}")


print("\n=== Example 5: Cycle Detection in Undirected Graph ===")
def has_cycle_undirected(graph, start):
    visited = set()
    # Queue stores tuples of (current_node, parent_node)
    queue = deque([(start, -1)])
    visited.add(start)
    
    while queue:
        node, parent = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, node))
            elif neighbor != parent:
                # We found a visited node that isn't the parent we came from!
                return True
    return False

cycle_graph = defaultdict(list)
# 0-1-2-0 (Cycle)
for u, v in [[0, 1], [1, 2], [2, 0]]:
    cycle_graph[u].append(v)
    cycle_graph[v].append(u)
    
print("Has cycle?:", has_cycle_undirected(cycle_graph, 0))


print("\n=== Example 6: Grid BFS (Shortest Path) ===")
# 0 = empty, 1 = wall. Find shortest path from (0,0) to (2,2)
grid = [
    [0, 0, 1],
    [1, 0, 0],
    [0, 1, 0]
]
ROWS, COLS = len(grid), len(grid[0])

def shortest_path_grid():
    queue = deque([(0, 0, 0)]) # (r, c, distance)
    visited = {(0, 0)}
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        r, c, dist = queue.popleft()
        
        if r == ROWS - 1 and c == COLS - 1:
            return dist
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < ROWS and 0 <= nc < COLS and 
                grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1))
    return -1

print(f"Shortest path length: {shortest_path_grid()}")
