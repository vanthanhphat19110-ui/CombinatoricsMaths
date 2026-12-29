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
        """Trả về danh sách các đỉnh bậc lẻ của đồ thị vô hướng."""
        if not self.directed:
            return sorted([i for i in self.adj if self.degree(i) % 2 != 0])
        return []

    # =======================================================================================
    # 01. CÁC THUẬT TOÁN DUYỆT ĐỒ THỊ (BFS & DFS).
    # Ghi chú: 
    #       list.pop(0): hoạt động như Queue (FIFO - First In First Out).
    #       list.pop(): hoạt động như Stack (LIFO - Last In First Out).
    # =======================================================================================

    def bfs_traversal(self, start):
        """Duyệt đồ thị theo chiều rộng: sử dụng Queue (FIFO - First In First Out)."""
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
        """Duyệt đồ thị theo chiều sâu: sử dụng Stack (LIFO - Last In First Out)."""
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

    # ======================================================================================
    # 02. TÌM CHU TRÌNH EULER HOẶC ĐƯỜNG ĐI EULER BẰNG THUẬT TOÁN HIERHOLZER.
    # Ý tưởng: Bắt đầu từ một đỉnh, đi theo các cạnh chưa qua cho đến khi gặp đỉnh
    # không còn cạnh nào đi tiếp được nữa thì đẩy đỉnh đó vào kết quả (vừa duyệt
    # bằng stack hiện tại, vừa đẩy đỉnh hết cạnh sang danh sách kết quả rồi đảo ngược).
    # ======================================================================================

    def hierholzer(self, start = None):
        """
        - Tìm chu trình Euler hoặc đường đi Euler bằng thuật toán Hierholzer.
        - Trả về danh sách thứ tự các đỉnh trên chu trình Euler hoặc đường đi Euler, hoặc trả về None nếu không tồn tại
        đường đi Euler và chu trình Euler.
        """
        if self.E == 0:
            return []

        # Kiểm tra điều kiện tồn tại Euler và xác định đỉnh xuất phát hợp lệ.
        if not self.directed:
            odd_degree_vertices = self.odd_degree_vertices()
            # Đồ thị vô hướng có chu trình Euler khi số đỉnh bậc lẻ bằng 0 (tất cả các đỉnh đều có bậc chẵn).
            # Đồ thị vô hướng có đường đi Euler khi số đỉnh bậc lẻ bằng 2 (khi đó, đường đi Euler sẽ bắt đầu ở đỉnh bậc lẻ này
            # và kết thúc ở đỉnh bậc lẻ kia).
            # Các trường hợp còn lại không tồn tại đường đi Euler và chu trình Euler.
            if len(odd_degree_vertices) not in (0, 2):
                return None

            # Đường đi Euler bắt buộc phải xuất phát từ 1 trong 2 đỉnh bậc lẻ.
            if (len(odd_degree_vertices) == 2):
                if start is None:
                    start = odd_degree_vertices[0]
                elif start not in odd_degree_vertices:
                    return None
            else: 
                # Chu trình Euler có thể bắt đầu từ đỉnh start (nếu có cạnh) hoặc đỉnh bất kỳ có bậc > 0.
                if start is None:
                    start = next((u for u in sorted(self.adj) if self.degree(u) > 0), 1)
                elif self.degree(start) == 0:
                    return None
        else:
            # Đồ thị có hướng kiểm tra bậc vào (in_degree) và bậc ra (out_degree).
            start_nodes = []
            end_nodes = []

            for u in range(1, self.V + 1):
                in_degree, out_degree = self.degree(u)
                if (out_degree - in_degree == 1):
                    start_nodes.append(u)
                elif (in_degree - out_degree == 1):
                    end_nodes.append(u)
                elif (in_degree != out_degree):
                    return None

            if len(start_nodes) == 1 and len(end_nodes) == 1:
                if start is None:
                    start = start_nodes[0]
                elif (start != start_nodes[0]):
                    return None
            elif len(start_nodes) == 0 and len(end_nodes) == 0:
                if start is None:
                    start = next((u for u in sorted(self.adj) if len(self.adj[u]) > 0), 1)
                elif len(self.adj.get(start, [])) == 0:
                    return None
            else:
                return None

        # Sao chép danh sách kề (chỉ lấy đỉnh kề, sắp xếp tăng dần) để xóa dần cạnh khi đi qua.
        temp_adj = {
            u: sorted([v for v, _ in self.adj.get(u, [])])
            for u in range(1, self.V + 1)
        }

        circuit = []
        stack = [start]

        while stack:
            u = stack[-1]
            if temp_adj[u]:
                v = temp_adj[u].pop(0)
                if not self.directed:
                    temp_adj[v].remove(u)
                stack.append(v)
            else:
                circuit.append(stack.pop())

        # Kiểm tra xem đã đi qua hết tất cả các cạnh chưa (tránh đồ thị bị chia thành nhiều thành phần rời nhau).
        if len(circuit) != self.E + 1:
            return None
        
        # Đảo ngược danh sách để thu được thứ tự đường đi Euler / chu trình Euler mong muốn.
        circuit.reverse()
        return circuit

    # Đặt bí danh (alias) để có thể gọi graph.euler() hoặc graph.hierholzer() đều được.
    euler = hierholzer

    # =========================================================================
    # 03. CÁC THUẬT TOÁN TÌM ĐƯỜNG ĐI NGẮN NHẤT (FIND THE SHORTEST PATH).
    # =========================================================================

    def bfs_shortestpath(self, start):
        """
        - Tìm đường đi ngắn nhất bằng BFS cho đồ thị không có trọng số (coi mọi cạnh đều có trọng số w = 1).
        - Trả về:
            - dist: danh sách khoảng cách ngắn nhất (số cạnh) từ start đến từng đỉnh.
            - parent: danh sách lưu đỉnh cha trực tiếp để truy vết đường đi.
        """
        dist = [float('inf')] * (self.V + 1)
        parent = [None] * (self.V + 1)
        queue = [start]
        dist[start] = 0

        while queue:
            u = queue.pop(0)
            for v, _ in self.adj.get(u, []):
                if dist[v] == float('inf'):
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    queue.append(v)
        return dist, parent

    def dijkstra(self, start):
        """
        - Thuật toán Dijkstra tìm đường đi ngắn nhất từ đỉnh start đến mọi đỉnh (áp dụng cho đồ thị có trọng số KHÔNG ÂM).
        - Ý tưởng: luôn chọn đỉnh có khoảng cách tạm thời nhỏ nhất bằng min-heap;
        nếu đi vòng qua đỉnh u sang đỉnh v rẻ hơn đường hiện tại tới đỉnh v thì cập nhật.
        """
        dist = [float('inf')] * (self.V + 1)
        parent = [None] * (self.V + 1)
        minHeap = [(0, start)]
        dist[start] = 0

        while minHeap:
            d, u = heapq.heappop(minHeap)

            if d > dist[u]:
                continue

            for v, w in self.adj.get(u, []):
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    heapq.heappush(minHeap, (dist[v], v))
        return dist, parent

    def bellman_ford(self, start):
        """
        - Thuật toán Bellman-Ford tìm đường đi ngắn nhất từ đỉnh start đến mọi đỉnh.
        - Thuật toán Bellman-Ford xử lý được đồ thị có cạnh mang trọng số âm và phát hiện được chu trình âm.
        - Ý tưởng: duyệt theo danh sách cạnh, lặp tối đa (V - 1) vòng; mỗi vòng duyệt
        tất cả các cạnh (u, v, w) để xem đi qua đỉnh u có làm đường tới đỉnh v rẻ hơn không ?
        - Trả về (dist, parent), hoặc (None, None) nếu phát hiện chu trình âm đi tới được từ đỉnh start.
        """
        dist = [float('inf')] * (self.V + 1)
        parent = [None] * (self.V + 1)
        dist[start] = 0

        # Đường đi đơn ngắn nhất trên đồ thị có V đỉnh đi qua tối đa (V - 1) cạnh, 
        # nên ta chỉ cần duyệt nới lỏng toàn bộ cạnh tối đa (V - 1) lần.
        for i in range(self.V - 1):
            updated = False
            for u in self.adj:
                if dist[u] == float('inf'):
                    continue

                for v, w in self.adj.get(u, []):
                    if dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
                        parent[v] = u
                        updated = True

            # Tối ưu: nếu trong cả vòng lặp không có khoảng cách nào giảm thêm thì dừng sớm.
            if not updated:
                break

        # Vòng kiểm tra thứ V: nếu vẫn còn tối ưu được thì đồ thị chắc chắn chứa chu trình có trọng số âm.
        for u in self.adj:
            if dist[u] == float('inf'):
                continue

            for v, w, in self.adj.get(u, []):
                if dist[u] + w < dist[v]:
                    return None, None # Tồn tại chu trình có trọng số âm.
        return dist, parent

    def floyd_warshall(self):
        """
        Thuật toán Floyd-Warshall tìm đường đi ngắn nhất giữa MỌI CẶP ĐỈNH.
        - Ý tưởng: dùng ma trận kề/khoảng cách, thực hiện V vòng lặp với k = 1,...,V;
        ở bước k, tính ma trận W^(k) bằng cách thử chọn đỉnh k làm đỉnh trung gian
        (nếu đi i -> k -> j rẻ hơn i -> j hiện tại thì cập nhật).
        - Trả về (dist, parent) là ma trận có kích thước (V + 1) x (V + 1), hoặc (None, None) nếu phát hiện chu trình âm.
        """
        # Khởi tạo ma trận W^(0) kích thước (V + 1) x (V + 1).
        dist = [[float('inf')] * (self.V + 1) for i in range(self.V + 1)]
        parent = [[None] * (self.V + 1) for i in range(self.V + 1)]

        # Khoảng cách từ mỗi đỉnh tới chính nó bằng 0.
        for i in range(self.V + 1):
            dist[i][i] = 0

        # Điền trọng số các cạnh trực tiếp từ danh sách kề vào ma trận ban đầu.
        for u in self.adj:
            for v, w in self.adj.get(u, []):
                if w < dist[u][v]:            # Nếu có nhiều cạnh nối giữa hai đỉnh u và v thì giữ cạnh nhỏ nhất.
                    dist[u][v] = w
                    parent[u][v] = u

        # Lần lượt thử từng đỉnh k (từ 1 đến V) làm đỉnh trung gian để tính W^(k).
        for k in range(1, self.V + 1):
            for i in range(1, self.V + 1):
                if dist[i][k] == float('inf'):
                    continue

                for j in range(1, self.V + 1):
                    if dist[k][j] == float('inf'):
                        continue

                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        parent[i][j] = parent[k][j]

        # Kiểm tra chu trình âm: nếu đường chéo chính có dist[i][i] < 0 thì có chu trình âm.
        for i in range(self.V + 1):
            if dist[i][i] < 0:
                return None, None
        return dist, parent
        
    # =========================================================================
    # 04. CÂY KHUNG NHỎ NHẤT (MINIMUM SPANNING TREE - PRIM & KRUSKAL)
    # =========================================================================

    def prim(self, start = 1):
        """
        Thuật toán Prim tìm cây khung nhỏ nhất bắt đầu từ đỉnh start.
        - Ý tưởng: mở rộng cây khung từng bước bằng cách dùng min-heap luôn chọn cạnh (u, v)
        có trọng số nhỏ nhất nối từ tập đỉnh đã thăm sang đỉnh v chưa thăm.
        - Trả về: (tree, total) gồm danh sách cạnh của cây khung và tổng trọng số, hoặc (None, None) nếu đồ thị không liên thông.
        """
        tree = []                                   # Danh sách các cạnh (u, v, w) thuộc cây khung.
        visited = set()                             # Tập các đỉnh đã nằm trong cây khung.
        total = 0                                   # Tổng trọng số của cây khung.
        minHeap = []                                # min-heap lưu các cạnh ứng viên dưới dạng (w, u, v).
        visited.add(start)

        # Đưa tất cả các cạnh xuất phát từ đỉnh start vào heap.
        for v, w in self.adj.get(start, []):
            heapq.heappush(minHeap, (w, start, v))

        while minHeap:
            w, u, v = heapq.heappop(minHeap)        # Lấy cạnh có trọng số nhỏ nhất ra.

            # Nếu đỉnh v đã thuộc cây khung rồi thì bỏ qua (tránh tạo chu trình).
            if v in visited:
                continue

            # Kết nạp đỉnh v và cạnh (u, v, w) vào cây khung.
            visited.add(v)
            tree.append((u, v, w))
            total += w

            # Đưa tiếp các cạnh kề của đỉnh v nối tới các đỉnh chưa thăm vào min-heap.
            for x, weight in self.adj.get(v, []):
                if x not in visited:
                    heapq.heappush(minHeap, (weight, v, x))

        # Nếu chưa đi qua đủ V đỉnh thì có nghĩa là đồ thị không liên thông hay không có cây khung.
        if len(visited) != self.V:
            return None, None
        return tree, total

    def kruskal(self):
        """
        Thuật toán Kruskal tìm cây khung nhỏ nhất bằng cách sử dụng cấu trúc Disjoint Set Union (DSU).
        - Ý tưởng: sắp xếp tất cả các cạnh theo trọng số tăng dần, lần lượt chọn cạnh nhỏ nhất
        mà không tạo chu trình (2 đầu mút thuộc 2 tập hợp gốc khác nhau) cho đến khi đủ (V - 1) cạnh.
        - Trả về: (tree, total) gồm danh sách cạnh và tổng trọng số của cây khung, hoặc (None, None) nếu đồ thị không liên thông.
        """
        # Khởi tạo cấu trúc Disjoint Set Union: ban đầu mỗi đỉnh là gốc (cha) của chính nó.
        parent = {x: x for x in range(1, self.V + 1)}

        def find(x):
            """Tìm gốc đại diện của tập hợp chứa đỉnh x (kèm nén đường đi - Path Compression)."""
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(u, v):
            """Hợp nhất hai tập hợp chứa u và v. Trả về False nếu u, v đã cùng tập hợp (tạo chu trình)."""
            rootU = find(u)
            rootV = find(v)

            if rootU == rootV:          # Cùng gốc -> nếu nối thêm cạnh (u, v) sẽ tạo chu trình.
                return False

            parent[rootV] = rootU
            return True

        tree = []                       # Danh sách các cạnh (u, v, w) được chọn vào cây khung.
        total = 0                       # Tổng trọng số của cây khung.
        edges = set()                   # Tập hợp các cạnh (w, u, v) để sắp xếp theo trọng số w.

        # Gom tất cả các cạnh từ danh sách kề.
        for u in self.adj:
            for v, w in self.adj.get(u, []):
                edges.add((w, u, v))

        # Sắp xếp các cạnh theo trọng số w tăng dần.
        sortedEdges = sorted(edges)

        # Duyệt từng cạnh từ rẻ nhất đến đắt nhất.
        for w, u, v in sortedEdges:
            if union(u, v):
                tree.append((u, v, w))
                total +=  w

            # Cây khung của đồ thị V đỉnh có đúng (V - 1) cạnh -> đủ cạnh thì dừng ngay.
            if len(tree) == self.V - 1:
                break

        # Kiểm tra đồ thị có liên thông hay không ?
        if len(tree) != self.V - 1:
            return None, None
        return tree, total

    # ===============================================================================
    # 05. LUỒNG CỰC ĐẠI VÀ LÁT CẮT CỰC TIỂU (MAX FLOW & MIN-CUT) - EDMONDS-KARP.
    # ===============================================================================

    def edmonds_karp(self, source, target):
        """
        - Thuật toán Edmonds-Karp tìm luồng cực đại từ đỉnh nguồn source đến đỉnh đích target.
        (Là cài đặt chuẩn của thuật toán Ford-Fulkerson dùng BFS để tìm đường tăng luồng ít cạnh nhất.)
        - Các bước:
            - Bước 01: Khởi tạo đồ thị thặng dư (residual graph): res[u][v] = w (cung thuận), res[v][u] = 0 (cung nghịch).
            - Bước 02: Dùng BFS từ đỉnh source trên đồ thị thặng dư tìm đường tăng luồng tới đỉnh target (chỉ đi qua cạnh có res[u][v] > 0).
            Nếu không đi được tới đỉnh target thì đã tìm thấy luồng cực đại -> Thuật toán dừng lại.
            - Bước 03: Tính delta = min khả năng thông qua thặng dư trên đường tăng luồng s -> ... -> t, cộng vào total.
            - Bước 04: Cập nhật đồ thị thặng dư: cung thuận res[u][v] -= delta, cung nghịch res[v][u] += delta.
            - Bước 05: Tính tập luồng thực tế: flow = {(u, v, max(0, w - res[u][v]))}.
        - Trả về: (total, flow, res) gồm giá trị luồng cực đại, tập cạnh kèm luồng và đồ thị thặng dư cuối cùng.
        """
        total = 0                                   # Giá trị luồng cực đại từ đỉnh start đến target.

        # Bước 01: Khởi tạo đồ thị thặng dư (residual graph): res[u][v] = w (cung thuận), res[v][u] = 0 (cung nghịch).
        res = {}
        for u in self.adj:
            res.setdefault(u, {})
            for v, w in self.adj.get(u, []):
                res.setdefault(v, {})
                res[u][v] = res[u].get(v, 0) + w    # Cộng dồn trọng số (hỗ trợ cả đa cạnh và không ghi đè cung đối xứng nếu có).
                res[v].setdefault(u, 0)             # Khởi tạo cung nghịch có trọng số 0 nếu chưa tồn tại.
        res.setdefault(source, {})
        res.setdefault(target, {})

        while True:
            # Bước 02: Tìm đường tăng luồng từ đỉnh source đến target bằng BFS trên đồ thị thặng dư res.
            parent = {source: None}                 # Vừa đánh dấu đỉnh đã thăm, vừa lưu đỉnh cha để truy vết.
            queue = [source]
            while queue and target not in parent:
                u = queue.pop(0)
                for v in sorted(res[u], key = str):
                    if v not in parent and res[u][v] > 0:
                        parent[v] = u
                        queue.append(v)

            # Nếu đỉnh target không được duyệt tới, nghĩa là không còn đường tăng luồng từ đỉnh source đến đỉnh target.
            # Thuật toán Ford-Fulkerson đã tìm được luồng cực đại.
            if target not in parent:
                break

            # Bước 03: Tính delta = min(c(e)) for all e in duongTangLuong khả năng thông qua thặng dư dọc đường tăng luồng s -> ... -> t.
            delta = float('inf')
            v = target
            while v != source:
                u = parent[v]
                delta = min(delta, res[u][v])
                v = u
            total += delta

            # Bước 04: Cập nhật đồ thị thặng dư: cung thuận giảm bớt delta, cung nghịch tăng thêm delta.
            v = target
            while v != source:
                u = parent[v]
                res[u][v] -= delta
                res[v][u] += delta
                v = u
            
        # Bước 05: Cập nhật tập luồng thực tế đi trên từng cạnh ban đầu: f(u, v) = max(0, w - res[u][v]).
        flow = {
            (u, v, max(0, w - res[u][v]))
            for u in self.adj for v, w, in self.adj.get(u, [])
        }

        return total, flow, res

    def min_cut(self, source, target):
        """
        - Tìm lát cắt cực tiểu từ đồ thị thặng dư sau khi chạy thuật toán Edmonds-Karp.
        - Theo định lý Max-Flow Min-Cut: tổng khả năng thông qua của lát cắt cực tiểu luôn bằng Max Flow.
            - Bước 01: Chạy edmonds_karp(source, target) để lấy đồ thị thặng dư cuối cùng res.
            - Bước 02: Trên đồ thị thặng dư cuối cùng res, duyệt BFS từ source (chỉ đi cạnh res[u][v] > 0) 
            để tìm tập đỉnh P tới được từ source.
            - Bước 03: Tập cạnh lát cắt gồm mọi cạnh gốc (u, v, w) có u thuộc P và v không thuộc P.
            - Bước 04: Tính tổng trọng số total của tập cạnh lát cắt.
        - Trả về: (total, P, edges).
        """
        # Bước 01: Chạy edmonds_karp(source, target) để lấy đồ thị thặng dư cuối cùng res.
        _, _, res = self.edmonds_karp(source, target)

        # Bước 02: Trên đồ thị thặng dư cuối cùng res, duyệt BFS từ source (chỉ đi cạnh res[u][v] > 0) 
        # để tìm tập đỉnh P tới được từ source.
        P = [source]
        queue = [source]
        while queue:
            u = queue.pop(0)
            for v, _ in self.adj.get(u, []):
                if v not in P and res[u][v] > 0:
                    P.append(v)
                    queue.append(v)

        # Bước 03: Tập cạnh lát cắt gồm mọi cạnh gốc (u, v, w) có u thuộc P và v không thuộc P.
        edges = [(u, v, w) for u in P for v, w in self.adj.get(u, []) if v not in P]

        # Bước 04: Tính tổng trọng số total của tập cạnh lát cắt.
        total = sum([w for _, _, w in edges])

        return total, P, edges

if __name__ == "__main__":
    # Khởi tạo đồ thị vô hướng:
    # edges = [(1, 2, 2), (1, 3, 1), (2, 3), (3, 4, 5), (4, 5, 3), (5, 1, 6)]
    # graph = Graph(5, edges, directed = False)
    # graph.add_edge(4, 1, 8)

    # Khởi tạo đồ thị có hướng:
    # edges = [(1, 2, 4), (1, 3, 5), (2, 3, -3), (3, 4, 2)]
    # graph = Graph(4, edges, directed = True)

    # print("Danh sach ke cua graph:")
    # print(graph.adj)

    # for i in range(1, 5 + 1):
    #     print(f"Bac cua dinh {i}: {graph.degree(i)}.")

    # print(f"Danh sach cac dinh co bac le: {graph.odd_degree_vertices()}.")

    # for i in range(1, 5 + 1):
    #     print(f"BFS traversal starts at {i}: {graph.bfs_traversal(i)}.")

    # for i in range(1, 5 + 1):
    #     print(f"DFS traversal starts at {i}: {graph.dfs_traversal(i)}.")

    # for i in range(1, 5 + 1):
    #     print(f"Hierholzer algorithm starts at {i}: {graph.hierholzer(i)}.")

    # for i in range(1, 5 + 1):
    #     print(f"BFS algorithm which finds the shortest path starts at {i}: {graph.bfs_shortestpath(i)}.")

    # for i in range(1, 5 + 1):
    #     print(f"Dijkstra algorithm which finds the shortest path starts at {i}: {graph.dijkstra(i)}.")

    # for i in range(1, 4 + 1):
    #     print(f"Bellman-Ford algorithm which finds the shortest path starts at {i}: {graph.bellman_ford(i)}.")

    # print(f"Floyd-Warshall algorithm: {graph.floyd_warshall()}")

    # for i in range(1, 5 + 1):
    #     print(f"Prim algorithm which finds the minimum spanning tree starts at {i}: {graph.prim(i)}.")

    # print(f"Kruskal algorithm: {graph.kruskal()}")

    flow_edges = {
            ('s', 'a', 8), ('s', 'b', 6), ('a', 'c', 5), ('b', 'd', 7),
            ('a', 'b', 3), ('c', 'd', 2), ('c', 't', 6), ('d', 't', 8)
        }
    flow_graph = Graph(6, flow_edges, directed = True)
    max_flow, flow_set, residual_graph = flow_graph.edmonds_karp('s', 't')
    min_cut, _, cut_edges = flow_graph.min_cut('s', 't')

    print(f"Max flow of Edmonds-Karp algorithm: {max_flow}")
    print(f"Luong tren tung cung: {sorted(flow_set)}")
    print(f"Final residual graph: {residual_graph}")
    print(f"Min cut of Edmonds-Karp algorithm: {min_cut}")
    print(f"Tap canh bi cat: {cut_edges}")