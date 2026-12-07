"""
Lab Exercise 7:
Minimum Spanning Tree - Prim's and Kruskal's Algorithms
"""


# Custom Min-Heap Implementation
class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        # Add item to the end and shift up to restore heap order
        self.heap.append(item)
        self._shift_up(len(self.heap) - 1)

    def pop(self):
        # Empty heap check
        if not self.heap:
            return None
        min_item = self.heap[0]
        last_item = self.heap.pop()
        # Move last item to root and shift down
        if self.heap:
            self.heap[0] = last_item
            self._shift_down(0)
        return min_item

    def is_empty(self):
        return len(self.heap) == 0

    def _shift_up(self, idx):
        # Move node up if its weight is smaller than its parent
        parent = (idx - 1) // 2
        while idx > 0 and self.heap[idx] < self.heap[parent]:
            self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
            idx = parent
            parent = (idx - 1) // 2

    def _shift_down(self, idx):
        # Move node down by swapping with the smaller of its two children
        n = len(self.heap)
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2

            # Check if left child is smaller
            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            # Check if right child is smaller
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            # If a smaller child exists, swap and continue down
            if smallest != idx:
                self.heap[idx], self.heap[smallest] = self.heap[smallest], self.heap[idx]
                idx = smallest
            else:
                break


# Custom Union-Find (Disjoint Set Union) Implementation
class UnionFind:
    def __init__(self, n):
        # Initially every vertex is its own parent with rank 0
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        # Find root of the set
        root = x
        while self.parent[root] != root:
            root = self.parent[root]

        # Path compression: point visited nodes directly to root
        while self.parent[x] != root:
            next_parent = self.parent[x]
            self.parent[x] = root
            x = next_parent

        return root

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        # Already in the same set (would form a cycle)
        if root_x == root_y:
            return False

        # Union by rank: attach smaller rank tree under larger rank tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True


# Graph Construction (Adjacency List for Prim's, Edge List for Kruskal's)
def create_graph(V):
    return [[] for _ in range(V)], []


def add_edge(adj, edge_list, u, v, w):
    # Undirected weighted edge in adjacency list
    adj[u].append((v, w))
    if u != v:
        adj[v].append((u, w))
    # Store edge as (u, v, w) in edge list
    edge_list.append((u, v, w))


# Prim's Algorithm
def prims_mst(V, adj):
    visited = [False] * V
    mst_edges = []
    total_cost = 0

    # Start from vertex 0 and push its edges into the min-heap
    visited[0] = True
    pq = MinHeap()
    for neighbor, weight in adj[0]:
        if not visited[neighbor]:
            pq.push((weight, 0, neighbor))

    # Pick lowest-cost edge connecting visited vertex to unvisited vertex
    while not pq.is_empty() and len(mst_edges) < V - 1:
        weight, u, v = pq.pop()

        # Skip if destination vertex is already visited
        if visited[v]:
            continue

        # Mark newly reached vertex as visited and add edge to MST
        visited[v] = True
        mst_edges.append((u, v, weight))
        total_cost += weight

        # Push edges of unvisited neighbours into the min-heap
        for neighbor, next_weight in adj[v]:
            if not visited[neighbor]:
                pq.push((next_weight, v, neighbor))

    # Check if graph is connected (MST needs V - 1 edges)
    if len(mst_edges) < V - 1:
        return False, mst_edges, total_cost
    return True, mst_edges, total_cost


# Kruskal's Algorithm
def kruskals_mst(V, edge_list):
    # Sort all edges in non-decreasing order of weight
    sorted_edges = sorted(edge_list, key=lambda edge: edge[2])

    uf = UnionFind(V)
    mst_edges = []
    total_cost = 0

    # Add edge to MST only if endpoints belong to different sets
    for u, v, weight in sorted_edges:
        if uf.union(u, v):
            mst_edges.append((u, v, weight))
            total_cost += weight
            if len(mst_edges) == V - 1:
                break

    # Check if graph is connected (MST needs V - 1 edges)
    if len(mst_edges) < V - 1:
        return False, mst_edges, total_cost
    return True, mst_edges, total_cost


# Memory Cleanup
def free_graph(adj, edge_list):
    # Clear adjacency list and edge list references
    if adj is not None:
        for neighbors in adj:
            neighbors.clear()
        adj.clear()
    if edge_list is not None:
        edge_list.clear()


# Display MST Output and Verify Both Algorithms Match
def display_mst_results(V, adj, edge_list):
    prim_ok, prim_edges, prim_cost = prims_mst(V, adj)
    kruskal_ok, kruskal_edges, kruskal_cost = kruskals_mst(V, edge_list)

    for name, ok, mst_edges, total_cost in [
        ("Prim's Algorithm", prim_ok, prim_edges, prim_cost),
        ("Kruskal's Algorithm", kruskal_ok, kruskal_edges, kruskal_cost),
    ]:
        print(f"  [{name}]")
        if not ok:
            print("    GRAPH IS DISCONNECTED – MST NOT POSSIBLE")
        else:
            if not mst_edges:
                print("    MST Edges: None (Single vertex)")
            else:
                print("    MST Edges (in selection order):")
                for u, v, w in mst_edges:
                    print(f"      {u} - {v} (cost: {w})")
            print(f"    Total Cost: {total_cost}")

    # Verify both algorithms produce the same total cost
    if prim_ok and kruskal_ok:
        if prim_cost == kruskal_cost:
            print(f"  Cost Verification: Matched (Total Cost = {prim_cost})")
        else:
            print(f"  Cost Verification: Mismatch (Prim = {prim_cost}, Kruskal = {kruskal_cost})")


# Take Input from the User
def user_input():
    try:
        print("Enter V, E:")
        line = input().split()
        while not line:
            line = input().split()
        V, E = int(line[0]), int(line[1])

        adj, edge_list = create_graph(V)
        print("Enter Edge Details (u, v, w):")
        for _ in range(E):
            edge = input().split()
            while not edge:
                edge = input().split()
            u, v, w = int(edge[0]), int(edge[1]), int(edge[2])
            add_edge(adj, edge_list, u, v, w)

        print("\nMinimum Spanning Tree Results:")
        display_mst_results(V, adj, edge_list)
        free_graph(adj, edge_list)
    except ValueError as e:
        print(f"Error: {e}")
    except EOFError:
        pass


# Test Case Helper Function
def run_test(test_num, name, V, edges):
    print("-" * 60)
    print(f"Test Case {test_num}: {name}")
    print(f"Vertices (V): {V}, Edges (E): {len(edges)}")
    print(f"Edges: {edges}")

    adj, edge_list = create_graph(V)
    for u, v, w in edges:
        add_edge(adj, edge_list, u, v, w)

    print("Output:")
    display_mst_results(V, adj, edge_list)
    free_graph(adj, edge_list)
    print()


if __name__ == "__main__":
    # Test Case 1: Connected Campus Network
    edges_tc1 = [
        (0, 1, 4), (0, 2, 3),
        (1, 2, 1), (1, 3, 2),
        (2, 3, 4), (3, 4, 2),
        (4, 5, 6), (3, 5, 5)
    ]
    run_test(1, "Connected Campus Network", 6, edges_tc1)

    # Test Case 2: Single Building (V = 1, E = 0)
    run_test(2, "Single Building", 1, [])

    # Test Case 3: Disconnected Graph
    edges_tc3 = [(0, 1, 5), (1, 2, 3), (3, 4, 7)]
    run_test(3, "Disconnected Graph", 5, edges_tc3)

    # Test Case 4: Parallel Edges and Self Loops
    edges_tc4 = [(0, 1, 10), (0, 1, 3), (1, 1, 2), (1, 2, 4), (0, 2, 8)]
    run_test(4, "Parallel Edges and Self Loops", 3, edges_tc4)

    # Test Case 5: Equal Edge Weights
    edges_tc5 = [(0, 1, 5), (1, 2, 5), (2, 3, 5), (0, 3, 5), (0, 2, 5)]
    run_test(5, "Equal Edge Weights", 4, edges_tc5)

    try:
        if input("Do you want to try Custom inputs (Y/N): ").upper() == 'Y':
            user_input()
    except EOFError:
        pass
