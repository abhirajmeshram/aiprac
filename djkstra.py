import heapq

# Graph
g = {
    'A': [('B', 2), ('C', 4)],
    'B': [('A', 2), ('C', 1), ('D', 7)],
    'C': [('A', 4), ('B', 1), ('D', 3)],
    'D': [('B', 7), ('C', 3)]
}

# Dijkstra Algorithm
def dijkstra(start):

    pq = []

    heapq.heappush(pq, (0, start))

    dist = {}

    for node in g:
        dist[node] = float('inf')

    dist[start] = 0

    while pq:

        cost, curr = heapq.heappop(pq)

        for n, w in g[curr]:

            new_cost = cost + w

            if new_cost < dist[n]:

                dist[n] = new_cost

                heapq.heappush(pq, (new_cost, n))

    return dist


# Run Algorithm
ans = dijkstra('A')

# Output
print("Shortest Distance :")

for node in ans:
    print(node, "=", ans[node])