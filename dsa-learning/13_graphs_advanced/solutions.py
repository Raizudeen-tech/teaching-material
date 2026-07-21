"""
Phase 13: Graphs Advanced - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""
import heapq
from collections import defaultdict, deque

# 1. Network Delay Time (LeetCode #743)
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V + E)
def networkDelayTime(times, n, k):
    adj = defaultdict(list)
    for u, v, w in times:
        adj[u].append((v, w))
        
    pq = [(0, k)]
    visited = set()
    t = 0
    
    while pq:
        w1, n1 = heapq.heappop(pq)
        if n1 in visited:
            continue
        visited.add(n1)
        t = max(t, w1)
        
        for n2, w2 in adj[n1]:
            if n2 not in visited:
                heapq.heappush(pq, (w1 + w2, n2))
                
    return t if len(visited) == n else -1

# 2. Cheapest Flights Within K Stops (LeetCode #787)
# Time Complexity: O(E * K)
# Space Complexity: O(V)
def findCheapestPrice(n, flights, src, dst, k):
    prices = [float("inf")] * n
    prices[src] = 0
    
    for i in range(k + 1):
        tmpPrices = prices.copy()
        
        for s, d, p in flights:
            if prices[s] == float("inf"):
                continue
            if prices[s] + p < tmpPrices[d]:
                tmpPrices[d] = prices[s] + p
        prices = tmpPrices
        
    return prices[dst] if prices[dst] != float("inf") else -1

# 3. Course Schedule II (LeetCode #210)
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
def findOrder(numCourses, prerequisites):
    adj = defaultdict(list)
    indegree = [0] * numCourses
    for dest, src in prerequisites:
        adj[src].append(dest)
        indegree[dest] += 1
        
    q = deque([i for i in range(numCourses) if indegree[i] == 0])
    res = []
    
    while q:
        node = q.popleft()
        res.append(node)
        for neighbor in adj[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)
                
    return res if len(res) == numCourses else []

# 4. Redundant Connection (LeetCode #684)
# Time Complexity: O(N * α(N)) ≈ O(N)
# Space Complexity: O(N)
def findRedundantConnection(edges):
    par = [i for i in range(len(edges) + 1)]
    rank = [1] * (len(edges) + 1)
    
    def find(n):
        if n == par[n]:
            return n
        par[n] = find(par[n])
        return par[n]
        
    def union(n1, n2):
        p1, p2 = find(n1), find(n2)
        if p1 == p2:
            return False
        if rank[p1] > rank[p2]:
            par[p2] = p1
            rank[p1] += rank[p2]
        else:
            par[p1] = p2
            rank[p2] += rank[p1]
        return True
        
    for n1, n2 in edges:
        if not union(n1, n2):
            return [n1, n2]

# 5. Accounts Merge (LeetCode #721)
# Time Complexity: O(N * K * α(N * K) + N * K * log(N * K)) where N accounts, K max emails
# Space Complexity: O(N * K)
class UnionFindForAccounts:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n
        
    def find(self, x):
        if x == self.par[x]:
            return x
        self.par[x] = self.find(self.par[x])
        return self.par[x]
        
    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)
        if p1 == p2: return False
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True

def accountsMerge(accounts):
    uf = UnionFindForAccounts(len(accounts))
    emailToAcc = {} # email -> account index
    
    for i, a in enumerate(accounts):
        for email in a[1:]:
            if email in emailToAcc:
                uf.union(i, emailToAcc[email])
            else:
                emailToAcc[email] = i
                
    emailGroup = defaultdict(list)
    for email, i in emailToAcc.items():
        root = uf.find(i)
        emailGroup[root].append(email)
        
    res = []
    for i, emails in emailGroup.items():
        name = accounts[i][0]
        res.append([name] + sorted(emails))
    return res

# 6. Min Cost to Connect All Points (LeetCode #1584)
# Time Complexity: O(N^2 log N)
# Space Complexity: O(N^2)
def minCostConnectPoints(points):
    N = len(points)
    adj = defaultdict(list)
    for i in range(N):
        x1, y1 = points[i]
        for j in range(i + 1, N):
            x2, y2 = points[j]
            dist = abs(x1 - x2) + abs(y1 - y2)
            adj[i].append([dist, j])
            adj[j].append([dist, i])
            
    res = 0
    visit = set()
    minH = [[0, 0]] # [cost, point]
    while len(visit) < N:
        cost, i = heapq.heappop(minH)
        if i in visit:
            continue
        res += cost
        visit.add(i)
        for neiCost, nei in adj[i]:
            if nei not in visit:
                heapq.heappush(minH, [neiCost, nei])
    return res

# 7. Custom: Implement Dijkstra from scratch
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V)
def shortestPath(graph, start, target):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    
    while pq:
        dist, node = heapq.heappop(pq)
        
        if node == target:
            return dist
            
        if dist > distances[node]:
            continue
            
        for neighbor, weight in graph[node]:
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
                
    return -1

# 8. Custom: Implement Union-Find from scratch
# Time Complexity: O(α(N)) amortized
# Space Complexity: O(N)
class CustomUnionFind:
    def __init__(self, n):
        self.root = [i for i in range(n)]
        self.rank = [1] * n
        
    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]
        
    def union(self, x, y):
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
            return True
        return False
