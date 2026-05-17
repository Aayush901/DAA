def dfs(graph, node, visited):

    visited.add(node)

    print(node, end=" ")

    for neighbor in graph[node]:

        if neighbor not in visited:

            dfs(graph, neighbor, visited)


# -------- Dynamic Input --------
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):

    node = input("Enter node name: ")

    neighbors = input(f"Enter neighbors of {node} separated by space: ").split()

    graph[node] = neighbors

start = input("Enter starting node: ")

visited = set()

# -------- Function Call --------
print("\nDFS Traversal:")

dfs(graph, start, visited)


#Enter number of nodes: 4
#Enter node name: A
#Enter neighbors of A separated by space: B C
#Enter node name: B
#Enter neighbors of B separated by space: D
#Enter node name: C
#Enter neighbors of C separated by space: D
#Enter node name: D
#Enter neighbors of D separated by space:
#Enter starting node: A