import heapq

# Graph
g = {
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('C', 1), ('D', 4)],
    'C': [('A', 3), ('B', 1), ('D', 5)],
    'D': [('B', 4), ('C', 5)]
}

# Prim's Algorithm
def prim(start):

    visited = []
    mst = []
    total = 0

    visited.append(start)

    edges = []

    # Add starting edges
    for n, w in g[start]:
        heapq.heappush(edges, (w, start, n))

    while edges:

        w, frm, to = heapq.heappop(edges)

        if to not in visited:

            visited.append(to)

            mst.append((frm, to, w))

            total += w

            # Add new edges
            for n, wt in g[to]:

                if n not in visited:
                    heapq.heappush(edges, (wt, to, n))

    return mst, total


# Run Algorithm
mst, cost = prim('A')

print("MST :", mst)

print("Cost :", cost)