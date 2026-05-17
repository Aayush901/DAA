# BFS Program in Python using Queue
# ---------------------------------

from collections import deque

def bfs(graph, start):

    visited = set()          # To store visited nodes
    queue = deque([start])   # Queue for BFS

    visited.add(start)

    while queue:

        node = queue.popleft()

        print(node, end=" ")

        # Traverse all neighbors
        for neighbor in graph[node]:

            if neighbor not in visited:

                visited.add(neighbor)
                queue.append(neighbor)


# -------- Dynamic Input --------

graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):

    # strip() removes extra spaces
    node = input("Enter node name: ").strip()

    neighbors = input(
        f"Enter neighbors of {node} separated by space: "
    ).strip().split()

    graph[node] = neighbors


start = input("Enter starting node: ").strip()


# -------- Function Call --------

print("\nBFS Traversal:")

bfs(graph, start)


# ---------------------------------
# SAMPLE INPUT
# ---------------------------------

# Enter number of nodes: 4

# Enter node name: 0
# Enter neighbors of 0 separated by space: 1 2

# Enter node name: 1
# Enter neighbors of 1 separated by space: 0 3

# Enter node name: 2
# Enter neighbors of 2 separated by space: 0

# Enter node name: 3
# Enter neighbors of 3 separated by space: 1

# Enter starting node: 0


# ---------------------------------
# OUTPUT
# ---------------------------------

# BFS Traversal:
# 0 1 2 3