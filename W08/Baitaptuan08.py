class Graph:
    def __init__(self, n, edges = set(), directed = True):
        self.directed = directed
        self.V = n
        self.E = 0
        self.adj = {} # danh sach ke: {1: [(2, 4), (3, 5)]}

        for e in edges:
            w = 1 if len(2) else e[2]
            self.add_edges(e[0], e[1], w)

    def add_edges(self, u, v, w = 1):
        self.adj.setdefault(u, [])
        self.adj[u].append((v, w))

        if not self.directed:
            self.adj.setdefault(v, [])
            self.adj[v].append((u, w))
        
        self.E += 1

    def neighbour(self, u):
        return sorted(self.adj[u])
    
    def emonds_karp(self, s, t):
        total = 0 # value of flow
        flow = {} # {(u, v, f)}, f = value(u->v)