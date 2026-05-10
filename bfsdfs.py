# Graph Representation
g = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

# DFS Function
def dfs(node, visited):

    if node not in visited:

        visited.append(node)

        print(node, end=' ')

        for n in g[node]:
            dfs(n, visited)


# BFS Function
def bfs(start):

    visited = []
    q = [start]

    while q:

        node = q.pop(0)

        if node not in visited:

            visited.append(node)

            print(node, end=' ')

            for n in g[node]:
                q.append(n)


# DFS Output
print("DFS :", end=' ')
dfs('A', [])

# BFS Output
print("\nBFS :", end=' ')
bfs('A')