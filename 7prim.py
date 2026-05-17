import sys

def prim_mst(graph, V):

    selected = [False] * V
    selected[0] = True

    print("\nEdge : Weight")

    for _ in range(V - 1):

        minimum = sys.maxsize
        x = 0
        y = 0

        for i in range(V):

            if selected[i]:

                for j in range(V):

                    if (not selected[j]) and graph[i][j]:

                        if minimum > graph[i][j]:

                            minimum = graph[i][j]
                            x = i
                            y = j

        print(x, "-", y, ":", graph[x][y])

        selected[y] = True


# -------- Dynamic Input --------
V = int(input("Enter number of vertices: "))

graph = []

print("Enter adjacency matrix:")

for i in range(V):

    row = list(map(int, input().split()))
    graph.append(row)

# -------- Call Function --------
prim_mst(graph, V)

#Enter number of vertices: 5

#Enter adjacency matrix:
#0 2 0 6 0
#2 0 3 8 5
#0 3 0 0 7
#6 8 0 0 9
#0 5 7 9 0