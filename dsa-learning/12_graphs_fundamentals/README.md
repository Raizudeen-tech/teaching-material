# Phase 12: Graphs — Fundamentals

Welcome to Phase 12! We're now entering the world of **Graphs**, one of the most versatile and important data structures in computer science. From social networks to GPS navigation systems, graphs are everywhere.

---

## 🎯 What You'll Learn
- Define what a graph is (vertices, edges, directed/undirected)
- Represent graphs using Adjacency Lists, Adjacency Matrices, and Edge Lists
- Traverse graphs using Breadth-First Search (BFS) and Depth-First Search (DFS)
- Find connected components in a graph
- Detect cycles in undirected and directed graphs
- Recognize implicit graphs (like 2D grids/mazes)
- Solve common patterns like Flood Fill and Island Counting

---

## 📚 Key Concepts

### 1. What is a Graph?
A graph is a non-linear data structure consisting of **Vertices** (or nodes) and **Edges** (lines connecting nodes).
- **Undirected Graph:** Edges have no direction (e.g., friendships on Facebook).
- **Directed Graph (Digraph):** Edges have direction (e.g., followers on Twitter).
- **Weighted Graph:** Edges have weights or costs (e.g., distance between cities).

> 💡 **Analogy:** Think of cities as vertices and the highways connecting them as edges. If a highway is a two-way street, it's an undirected edge. If it's a one-way street, it's a directed edge!

### 2. Graph Representations
| Representation | Description | Space Complexity | Best For |
|----------------|-------------|------------------|----------|
| **Adjacency List** | A dictionary/list where each node points to a list of its neighbors. | O(V + E) | Sparse graphs (few edges), iterating over neighbors quickly. |
| **Adjacency Matrix** | A 2D array of size V x V where `matrix[i][j] = 1` if an edge exists. | O(V²) | Dense graphs, quick edge lookups O(1). |
| **Edge List** | A simple list of all edges `[[u, v], ...]`. | O(E) | Simple storage, Kruskal's algorithm. |

*(Note: Adjacency List is the most common representation used in interviews!)*

### 3. Graph Traversals
Unlike trees, graphs can have cycles, so we MUST keep track of `visited` nodes to avoid infinite loops!

#### Breadth-First Search (BFS)
Explores the graph level-by-level, radiating outwards from the starting node.
- **Data Structure:** Queue
- **Use Case:** Finding the shortest path in an unweighted graph.

#### Depth-First Search (DFS)
Explores as deep as possible along each branch before backtracking.
- **Data Structure:** Stack (or recursion)
- **Use Case:** Exploring all possibilities, topological sorting, connected components.

### 4. Connected Components
A connected component is a maximal set of vertices such that there is a path between any pair of vertices in the set. You can count them by looping through all nodes and launching a BFS/DFS from every unvisited node.

### 5. Cycle Detection
- **Undirected Graph:** A cycle exists if during DFS/BFS you encounter a visited node that is NOT the immediate parent you came from.
- **Directed Graph:** A cycle exists if during DFS you encounter a node that is currently in your recursion stack (a "visiting" state).

### 6. Implicit Graphs (2D Grids)
Many problems give you a 2D grid/matrix instead of a formal graph. The grid *is* the graph! Each cell is a vertex, and its edges connect to adjacent cells (up, down, left, right).
- Common patterns: Flood Fill, Number of Islands, Shortest path in a maze.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Vertex (Node)** | A fundamental unit of the graph. |
| **Edge** | A connection between two vertices. |
| **Degree** | The number of edges connected to a vertex. In directed graphs, we have in-degree and out-degree. |
| **Cycle** | A path that starts and ends at the same vertex without traversing any edge twice. |
| **Bipartite Graph** | A graph whose vertices can be divided into two independent sets such that every edge connects a vertex in one to the other. |

---

## 💡 Practice Tips
1. Always remember the `visited` set! Forgetting it is the #1 cause of infinite loops in graph problems.
2. In grid problems, standard BFS/DFS is used, but instead of iterating over an adjacency list, you generate neighbors dynamically using direction arrays like `[(0,1), (1,0), (0,-1), (-1,0)]`.
3. If the problem asks for the *shortest path* on an unweighted graph (or grid), BFS is guaranteed to be the right choice.
4. Adjacency lists can be easily built in Python using `collections.defaultdict(list)`.

---

## 📝 What's Next?
You should now be able to:
- [ ] Build a graph adjacency list from an edge list
- [ ] Perform BFS and DFS reliably
- [ ] Find connected components
- [ ] Traverse a 2D grid using graph algorithms
