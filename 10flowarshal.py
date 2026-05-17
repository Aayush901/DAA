INF = 99999

def floyd_warshall(graph, V):

    dist = []

    # Copy graph into distance matrix
    for i in range(V):
        dist.append(graph[i][:])

    # Floyd Warshall Algorithm
    for k in range(V):

        for i in range(V):

            for j in range(V):

                dist[i][j] = min(dist[i][j],
                                 dist[i][k] + dist[k][j])

    # Print Result
    print("\nShortest Distance Matrix:")

    for i in range(V):

        for j in range(V):

            if dist[i][j] == INF:
                print("INF", end=" ")

            else:
                print(dist[i][j], end=" ")

        print()


# -------- Dynamic Input --------
V = int(input("Enter number of vertices: "))

graph = []

print("Enter adjacency matrix:")
print("Use 99999 for INF (no direct edge)")

for i in range(V):

    row = list(map(int, input().split()))
    graph.append(row)

# -------- Call Function --------
floyd_warshall(graph, V)

#Enter number of vertices: 4
#Enter adjacency matrix:
#0 5 99999 10
#99999 0 3 99999
#99999 99999 0 1
#99999 99999 99999 0