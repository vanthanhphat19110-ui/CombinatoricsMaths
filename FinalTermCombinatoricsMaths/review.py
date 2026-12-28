import heapq

class Graph:
    def __init__(self, n ,edges = (), directed = False):
        """
        Khởi tạo đồ thị bằng danh sách kề (Adjacency list):
        - n: số lượng đỉnh của đồ thị (các đỉnh đánh số từ 1 đến n).
        - edges: tuple/set/list các cạnh, mặc định là tuple rỗng () (immutable - không thể thay đổi sau khi khởi tạo).
        Mỗi cạnh có dạng (u, v) (mặc định trọng số w = 1) hoặc (u, v, w).
        - directed: False là đồ thị vô hướng, True là đồ thị có hướng.
        """
        self.directed = directed    # Đồ thị vô hướng (mặc định) hay có hướng.
        self.V = n                  # Số đỉnh.
        self.E = 0                  # Số cạnh.
        self.adj = {}               # Sử dụng dictionary để lưu danh sách kề: {u: [(v1, w1), (v2, w2), (v3, w3),...]}.

        # Duyệt qua từng cạnh ban đầu để thêm vào đồ thị.
        for e in edges:
            if len(e) == 3:         # Cạnh có trọng số (u, v, w).
                u, v, w = e
            else:                   # Cạnh không ghi trọng số thì mặc định w = 1.
                w = 1
                u, v = e
            self.add_edge(u, v, w)

    def add_edge(self, u, v, w = 1):
        """Thêm một cạnh nối từ u đến v có trọng số w (mặc định w = 1)."""
        # Khởi tạo danh sách kề rỗng cho u nếu u chưa có trong dictionary.
        self.adj.setdefault(u, [])
        self.adj[u].append((v, w))

        if not self.directed:           # Nếu đồ thị vô hướng thì thêm cả chiều ngược lại từ đỉnh v đến đỉnh u.
            self.adj.setdefault(v, [])
            self.adj[v].append((u, w))
        else:
            # Với đồ thị có hướng, vẫn tạo key v rỗng để nếu v không có cạnh đi ra
            # thì tra cứu self.adj[v] không bị lỗi KeyError.
            self.adj.setdefault(v, [])
        self.E += 1                     # Tăng thêm một cạnh.

    def degree(self, u):
        """
        Tính bậc của đỉnh u:
        - Đồ thị vô hướng: trả về bậc của đỉnh u.
        - Đồ thị có hướng: trả về tuple (bậc vào - in_degree, bậc ra - out_degree).
        """
        if not self.directed:
            return len(self.adj.get(u, []))
        else:
            # Bậc vào: đếm số cung từ mọi đỉnh i đi tới đỉnh u.
            in_degree = sum([1 for i in self.adj for j, _ in self.adj[i] if j == u])
            # Bậc ra: số cung xuất phát từ đỉnh u.
            out_degree = len(self.adj.get(u, []))
            return in_degree, out_degree

    def neighbor(self, u):
        """Trả về danh sách các đỉnh kề của u theo thứ tự tăng dần (ascending)."""
        return sorted([i for i, _ in self.adj.get(u, [])])

    def has_edge(self, u, v):
        """Kiểm tra xem có cạnh nối từ đỉnh u sang đỉnh v hay không ?"""
        return v in self.neighbor(u)

    def odd_degree_vertices(self):
        """Trả về danh sách các đỉnh bậc lẻ (odd-degree vertices) của đồ thị vô hướng."""
        if not self.directed:
            return sorted([i for i in self.adj if self.degree(i) % 2 != 0])
        return []

    # =======================================================================================
    # 01. CÁC THUẬT TOÁN DUYỆT ĐỒ THỊ (BFS & DFS).
    # Ghi chú: 
    #       list.pop(0): hoạt động như Queue (FIFO - First In First Out).
    #       list.pop(): hoạt dộng như Stack (LIFO - Last In First Out).
    # =======================================================================================

    def bfs_traversal(self, start):
        """Duyệt đồ thị theo chiều rộng (BFS - Breadth First Search): sử dụng Queue (FIFO - First In First Out)."""
        traversal = [start]                   # Lưu trữ thứ tự các đỉnh được duyệt.
        queue = [start]                       # Hàng đợi chứa các đỉnh chờ duyệt.
        visited = [False] * (self.V + 1)      # Đánh dấu đỉnh đã thăm (1,...,V), ban đầu tất cả đều là False.
        visited[start] = True

        while queue:
            u = queue.pop(0)                  # Lấy đỉnh u ở đầu hàng đợi ra xét.
            for v in self.neighbor(u):        # Duyệt các đỉnh v kề với đỉnh u theo thứ tự tăng dần.
                if not visited[v]:
                    visited[v] = True         # Đánh dấu đỉnh v đã được thăm.
                    traversal.append(v)       # Lưu trữ đỉnh v vào cuối danh sách thứ tự các đỉnh được duyệt.
                    queue.append(v)
        return traversal

    def dfs_traversal(self, start):
        traversal = []                         # Lưu trữ thứ tự các đỉnh được duyệt.
        stack = [start]                        # Ngăn xếp chứa các đỉnh chờ duyệt.
        visited = [False] * (self.V + 1)       # Đánh dấu đỉnh đã thăm (1,...,V), ban đầu tất cả đều là False.

        while stack:
            u = stack.pop()                    # Lấy đỉnh u ở đỉnh ngăn xếp ra xét.

            if visited[u]:                     # Nếu đỉnh u đã được thăm rồi thì bỏ qua.
                continue

            visited[u] = True                  # Đánh dấu đỉnh u đã được thăm rồi.
            traversal.append(u)                # Lưu trữ đỉnh u vào cuối danh sách thứ tự các đỉnh được duyệt.

            # Đẩy các đỉnh kề theo thứ tự giảm dần vào stack
            # để đỉnh nhỏ hơn nằm ở trên cùng và được lấy ra xét trước.
            for v in reversed(self.neighbor(u)):
                if not visited[v]:
                    stack.append(v)
        return traversal

if __name__ == "__main__":
    # Khởi tạo graph.
    edges = [(1, 2, 2), (1, 3, 1), (2, 3), (3, 4, 5), (4, 5, 3), (5, 1, 6)]
    graph = Graph(5, edges, directed = False)
    graph.add_edge(4, 1, 8)

    # print("Danh sach ke cua graph:")
    # print(graph.adj)

    # for i in range(1, 5 + 1):
    #     print(f"Bac cua dinh {i}: {graph.degree(i)}.")

    # print(f"Danh sach cac dinh co bac le: {graph.odd_degree_vertices()}.")

    # for i in range(1, 5 + 1):
    #     print(f"BFS traversal starts at {i}: {graph.bfs_traversal(i)}.")

    # for i in range(1, 5 + 1):
    #     print(f"DFS traversal starts at {i}: {graph.dfs_traversal(i)}.")