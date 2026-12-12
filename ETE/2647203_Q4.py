from collections import deque


def create(V):
    return [[] for _ in range(V)]


def insert(grp, edge):
    u = int(edge[0])
    v = int(edge[1])

    if v not in grp[u]:
        grp[u].append(v)
    if u != v and u not in grp[v]:
        grp[v].append(u)


def BFS(grp, s, V):
    op = []
    isv = [False] * V
    q = deque([s])
    isv[s] = True

    while q:
        curr = q.popleft()
        op.append(curr)
        for v in grp[curr]:
            if not isv[v]:
                isv[v] = True
                q.append(v)

    return op


def DFS(grp, s, V):
    op = []
    isv = [False] * V
    st = [s]

    while st:
        curr = st.pop()
        if isv[curr]:
            continue
        isv[curr] = True
        op.append(curr)

        # Push neighbors in reverse so traversal order matches left-to-right neighbor order
        for v in reversed(grp[curr]):
            if not isv[v]:
                st.append(v)

    return op


V = int(input("Enter no of Vertices: "))
E = int(input("Enter no of Edges: "))
grp = create(V)

print("Enter Edges")
for _ in range(E):
    u, v = input("U V   ").split()
    insert(grp, (u, v))

s = int(input("Enter Start :  "))

print("BFS :  ", *BFS(grp, s, V))
print("DFS :  ", *DFS(grp, s, V))