import heapq

# Heuristic Function
def h(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# A* Algorithm
def astar(grid, start, goal):

    pq = []
    heapq.heappush(pq, (0, start))

    parent = {}
    cost = {}

    parent[start] = None
    cost[start] = 0

    moves = [
        (0, 1),   # Right
        (0, -1),  # Left
        (1, 0),   # Down
        (-1, 0)   # Up
    ]

    while pq:

        curr = heapq.heappop(pq)[1]

        if curr == goal:
            break

        for m in moves:

            nr = curr[0] + m[0]
            nc = curr[1] + m[1]

            nxt = (nr, nc)

            # Boundary Check
            if nr < 0 or nr >= len(grid):
                continue

            if nc < 0 or nc >= len(grid[0]):
                continue

            # Obstacle Check
            if grid[nr][nc] == 1:
                continue

            new_cost = cost[curr] + 1

            if nxt not in cost or new_cost < cost[nxt]:

                cost[nxt] = new_cost

                priority = new_cost + h(nxt, goal)

                heapq.heappush(pq, (priority, nxt))

                parent[nxt] = curr

    # No Path
    if goal not in parent:
        return []

    # Path Reconstruction
    path = []

    node = goal

    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()

    return path


# Grid
grid = [
    [0, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

start = (0, 0)
goal = (3, 3)

ans = astar(grid, start, goal)

print("Path :", ans)