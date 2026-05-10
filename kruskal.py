# Edges -> (cost, node1, node2)

edges = [
    (1, 'A', 'B'),
    (2, 'A', 'C'),
    (3, 'B', 'C'),
    (4, 'B', 'D'),
    (5, 'C', 'D')
]

# Parent Initialization
parent = {
    'A': 'A',
    'B': 'B',
    'C': 'C',
    'D': 'D'
}

# Find Function
def find(x):

    if parent[x] != x:
        parent[x] = find(parent[x])

    return parent[x]


# Union Function
def union(a, b):

    parent[find(a)] = find(b)


# Sort Edges by Cost
edges.sort()

mst = []
total = 0

# Kruskal Algorithm
for cost, u, v in edges:

    # Avoid Cycle
    if find(u) != find(v):

        union(u, v)

        mst.append((u, v, cost))

        total += cost


# Output
print("MST :", mst)

print("Cost :", total)