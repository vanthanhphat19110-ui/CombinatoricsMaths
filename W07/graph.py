import heapq

class Graph:
    def __init__(self, n, edges = (), directed = False):
        self.V = n # So dinh
        self.E = 0 # So canh
        self.directed = directed # co huong hay khong ?
        self.adj = {} # Danh sach ke: {1: [(2, 5), (4, 6)]}

        for e in edges:
            if (len(e) == 3):
                u, v, w = e
            else:
                u, v = e
                w = 1
            self.add_edges(u, v, w)


    def add_edges(self, u, v, w = 1):
        self.E += 1

        self.adj.setdefault(u, [])
        self.adj[u].append((v, w))

        if not self.directed:
            self.adj.setdefault(v, [])
            self.adj[v].append((u, w))

    def bfs_shortestpath(self, start):
        # w = 1
        dist = [float('inf')] * (self.V + 1)
        parent = [None] * (self.V + 1)
        queue = []

        dist[start] = 0
        queue.append(start)

        while queue:
            u = queue.pop(0)

            for v,_ in self.adj[u]:
                if dist[v] == float('inf'):
                    queue.append(v)
                    dist[v] = dist[u] + 1
                    parent[v] = u

        return dist, parent
    
    def dijkstra(self, start):
        dist = [float('inf')] * (self.V + 1)
        parent = [None] * (self.V + 1)
        queue = []

        dist[start] = 0
        queue.append((0, start))

        while queue:
            d, u = heapq.heappop(queue)

            if d > dist[u]:
                continue

            for v, w in self.adj[u]:
                newDist = dist[u] + w
                if newDist < dist[v]:
                    heapq.heappush(queue, (newDist, v))
                    dist[v] = newDist
                    parent[v] = u

        return dist, parent
    

    def prim(self, start):
        tree = []
        visited = set()
        visited.add(start)
        total = 0
        heap = []

        for v, w in self.adj[start]:
            heapq.heappush(heap, (w, start, v))

        while heap:
            w, u, v = heapq.heappop(heap)

            if v in visited:
                continue

            visited.add(v)
            total += w
            tree.append((u, v, w))

            for x, weight in self.adj[v]:
                if x not in visited:
                    heapq.heappush(heap, (weight, v, x))

        if len(visited) != self.V:
            return None, None

        return tree, total

    def kruskal(self, start):
        parent = {x: x for x in range(1, self.V + 1)}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(u, v):
            rootU = find(u)
            rootV = find(v)

            if rootU == rootV:
                return False
            
            parent[rootV] = rootU
            return True
        
        tree = []
        edges = set()
        price = 0

        for u in self.adj:
            for v, w in self.adj[u]:
                edges.add((w, u, v))

        sorted_edges = sorted(edges)

        for w, u, v in sorted_edges:
            if union(u, v):
                price += w
                tree.append((u, v, w))

            if len(tree) == self.V - 1:
                break

        return tree, price

if __name__ == "__main__":
    edges = [(1, 3, 4), (1, 4, 3), (1, 5, 2), (2, 3, 6), (2, 5, 5), (4, 5, 1)]
    g = Graph(5, edges, directed = False)
    print(g.adj)
    print(g.bfs_shortestpath(1))
    print(g.dijkstra(1))
    print(g.prim(1))
    print(g.kruskal)