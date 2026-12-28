class Graph:
    def __init__(self, n, edges = {}, directed = False):
        self.directed = directed
        self.V = n # so dinh
        self.E = 0
        self.adj = {} # danh sach ke {1: [(2, 3), (3, 4)]}

        for e in edges:
            if len(e) == 3:
                u, v, w = e
            else:
                u, v = e
                w = 1
            self.add_edge(u, v, w)

    def add_edge(self, u, v, w = 1):
        self.adj.setdefault(u, [])
        self.adj[u].append((v, w))

        if not self.directed:
            self.adj.setdefault(v, [])
            self.adj[v].append((u, w))

        self.E += 1

    def degree(self, u):
        # directed (in_degree, out_degree) or undirected
        if not self.directed:
            return len(self.adj[u])
        else:
            inDegree = sum([1 for i in self.adj for j,_ in self.adj[i] if j == u])
            # for i in self.adj:
            #     for j, w in self.adj[i]:
            #         if j == u: 
            #             inDegree += 1

            outDegree = len(self.adj[u])
            return inDegree, outDegree

    def neighbors(self, u):
        # ascending
        return sorted([i for i,_ in self.adj[u]])

    def has_edge(self, u, v):
        # return bool
        return v in self.neighbors(u)
    
    def odd_vertices(self):
        # undirected
        if not self.directed:
            return [i for i in self.adj if self.degree(i) % 2 != 0]
        
    def bfs_traversal(self, start):
        traversal_order = []
        traversal_order.append(start)

        queue = []
        queue.append(start)

        visited = [False] * (self.V + 1)
        visited[start] = True

        while(queue):
            u = queue.pop(0)
            for v in self.neighbors(u):
                if not visited[v]:
                    queue.append(v)
                    traversal_order.append(v)
                    visited[v] = True

        # queue: list.pop(0)
        # stack: list.pop()

        return traversal_order
    
    def dfs_traversal(self, start):
        traversal_order = []
        stack = []
        stack.append(start)
        visited = [False] * (self.V + 1)
        while(stack):
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            traversal_order.append(u)

            for v in self.neighbors(u):
                if not visited[v]:
                    stack.append(v)

        # queue: list.pop(0)
        # stack: list.pop()

        return traversal_order

    def dfs_recurrence(self, start):
        traversal_order = []
        visited = set()

        def dfs(i):
            visited.add(i)
            traversal_order.append(i)

            for n in self.neighbors(i):
                if n not in visited:
                    dfs(n)

        dfs(start)

        return traversal_order
        

if __name__ == "__main__":
    edges = {(1, 3, 1), (2, 3), (3, 4, 5), (4, 5, 3), (5, 1, 6)}
    g = Graph(5, edges, directed = False)
    g.add_edge(4, 1, 8)
    print(g.adj)
    print(g.bfs_traversal(1))
    print(g.dfs_traversal(1))
    print(g.dfs_recurrence(1))