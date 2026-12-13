from collections import deque

class Graph:
    def __init__(self, n, edges = {}, directed = False):
        self.directed = directed
        self.V = n # Số đỉnh.
        self.E = 0 # Số cạnh.
        self.adj = {} # Danh sách kề: {1: [(2, 3), (3, 4)]}.
        
        if edges:
            for edge in edges:
                self.add_edge(*edge) # Tự động truyền (u, v) hoặc (u, v, w).


    def add_edge(self, u, v, w = 1):
        self.adj.setdefault(u, [])
        self.adj[u].append((v, w))

        if not self.directed:
            self.adj.setdefault(v, [])
            self.adj[v].append((u, w))

        self.E += 1


    def degree(self, u):
        # directed (inDegree, outDegree) or undirected. 
        outDegree = len(self.adj[u])

        if (self.directed):
            inDegree = sum([1 for i in self.adj for j,_ in self.adj[i] if j == u])
            # for i in self.adj.keys():
            #     for edge in self.adj[i]:
            #         if edge[0] == u:
            #             inDegree += 1
            return inDegree, outDegree

        return outDegree


    def neighbour(self, u):
        # ascending.
        return sorted([i for i,_ in self.adj[u]])


    def has_edge(self, u, v):
        # return bool.
        # return v in self.adj[u]
        return v in self.neighboors(u)


    def odd_vertices(self):
        # undirected.
        # l = []
        if not self.directed:
            # for u in self.adj:
            #     if self.degree(u) % 2 != 0:
            #         l.append(u)
            # return l
            return [i for i in self.adj if self.degree(i) % 2 != 0]

    def bfs_traversal(self, start):
        if start not in self.adj:
            return []

        q = deque()
        visited = {start}
        traversal = []

        q.append(start)
        while q:
            u = q.popleft()
            traversal.append(u)

            for v in self.neighbour(u):
                if v not in visited:
                    visited.add(v)
                    q.append(v)

        return traversal


    def dfs_traversal(self, start):
        if start not in self.adj:
            return []

        q = deque()
        visited = set()
        traversal = []

        q.append(start)
        while q:
            u = q.pop()

            if (u in visited):
                continue

            visited.add(u)
            traversal.append(u)

            for v in self.neighbour(u):
                if v not in visited:
                    q.append(v)

        return traversal


    # DFS_recursion.
    def DFS(self, start):
        visited = set()
        order = []
        def dfs(i):
            visited.add(i)
            order.append(i)
            for nei in self.neighbour(i):
                if nei not in visited:
                    dfs(nei)
        dfs(start)
        return order
    
if __name__ == "__main__":
    edges = {(1, 3, 1), (2, 3), (3, 4, 5), (4, 5, 3), (5, 1, 6)}
    g = Graph(5, edges, directed = False)
    g.add_edge(4, 1, 8)
    print(g.adj)
    print(g.bfs_traversal(1))
    print(g.dfs_traversal(1))
    print(g.DFS(1))