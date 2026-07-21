# Phase 13: Graphs — Advanced

Welcome to the advanced world of graphs! Now that you know how to traverse basic graphs using BFS and DFS, it's time to tackle real-world problems like finding the shortest path, detecting dependencies, and optimizing networks.

---

## 🎯 What You'll Learn
- Working with Weighted Graphs
- Finding shortest paths using Dijkstra's and Bellman-Ford algorithms
- Resolving dependencies with Topological Sort
- Grouping connected components efficiently using Union-Find (Disjoint Set Union)
- Building a Minimum Spanning Tree (MST) using Kruskal's and Prim's algorithms
- Knowing exactly which algorithm to use when

---

## 📚 Key Concepts

### 1. Weighted Graphs & Shortest Paths
In many real-world scenarios, edges have "weights" (costs, distances, time).
> 💡 **Analogy:** Imagine a road network. Unweighted graphs just show if roads exist between cities. Weighted graphs show the distance or time it takes to travel between them. Going from Delhi to Mumbai might have a cost of 1400 (km).

#### Shortest Path Algorithms Summary:
- **BFS:** Use for unweighted graphs (all edges have cost 1).
- **Dijkstra's Algorithm:** Use for graphs with non-negative weights. It works like a greedy algorithm, exploring the closest unvisited node using a Priority Queue.
- **Bellman-Ford Algorithm:** Use when graph has negative weight edges. It relaxes all edges V-1 times.

### 2. Topological Sort
Used for Directed Acyclic Graphs (DAGs) to find a linear ordering of vertices where for every directed edge U -> V, vertex U comes before V.
> 💡 **Analogy:** Think of course prerequisites in college. You must complete "Programming 101" before "Data Structures". Topological sort gives you the valid sequence to take your classes.

Can be implemented using Kahn's Algorithm (BFS based on in-degrees) or DFS.

### 3. Union-Find (Disjoint Set Union)
A data structure that tracks a set of elements partitioned into a number of disjoint (non-overlapping) subsets. Perfect for finding connected components.
> 💡 **Analogy:** Imagine social circles. Rahul knows Priya, so they are in one circle. If Priya meets Amit, Amit joins their circle. Union-Find quickly tells us if Rahul and Amit are in the same circle (Find) and merges circles when new connections are made (Union).

**Key Optimizations:**
- **Path Compression:** Flattens the tree structure during `find()` operations.
- **Union by Rank:** Attaches the smaller tree to the root of the larger tree during `union()`.

### 4. Minimum Spanning Tree (MST)
A subset of edges that connects all vertices in a connected, undirected, weighted graph with the minimum possible total edge weight.
> 💡 **Analogy:** You are laying fiber optic cables to connect multiple cities. An MST gives you the layout that connects all cities using the absolute minimum length of cable.

- **Kruskal's Algorithm:** Sorts edges by weight and uses Union-Find to pick edges without forming cycles.
- **Prim's Algorithm:** Starts from a node and greedily grows the MST using a Priority Queue.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Relaxation** | The process of updating the shortest distance to a node if a shorter path is found. |
| **DAG** | Directed Acyclic Graph. A graph with directed edges and no cycles. |
| **In-degree** | The number of incoming edges to a node. |
| **Component** | A subgraph where any two vertices are connected by a path. |
| **Spanning Tree** | A subgraph that is a tree and includes all the vertices of the original graph. |

---

## 💡 Practice Tips
1. Always check if the graph is directed or undirected.
2. If finding a shortest path, check if edges can be negative. If no, use Dijkstra's. If yes, use Bellman-Ford.
3. When solving dependency problems, Topological Sort (Kahn's Algorithm) is usually the easiest way.
4. If a problem involves dynamically connecting elements or finding cycles in undirected graphs, think Union-Find.
5. Practice implementing Union-Find from memory; it's a very common requirement.

---

## 📝 What's Next?
You should be able to:
- [ ] Implement Dijkstra's algorithm using `heapq`.
- [ ] Write a Union-Find class with path compression and union by rank.
- [ ] Apply Kahn's algorithm for topological sorting.
- [ ] Solve shortest path and MST problems confidently on LeetCode.
