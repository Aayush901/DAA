from itertools import permutations

def travelling_salesman_problem(graph, start):

    vertices = list(range(len(graph)))

    vertices.remove(start)

    min_path = float('inf')

    for perm in permutations(vertices):

        current_cost = 0
        k = start

        for j in perm:

            current_cost += graph[k][j]
            k = j

        current_cost += graph[k][start]

        min_path = min(min_path, current_cost)

    return min_path


# -------- Dynamic Input --------
n = int(input("Enter number of cities: "))

graph = []

print("Enter cost matrix:")

for i in range(n):

    row = list(map(int, input().split()))
    graph.append(row)

start = int(input("Enter starting city (0 to n-1): "))

# -------- Function Call --------
result = travelling_salesman_problem(graph, start)

print("\nMinimum Traveling Cost =", result)


#Enter number of cities: 4
#Enter cost matrix:
#0 10 15 20
#10 0 35 25
#15 35 0 30
#20 25 30 0
#Enter starting city (0 to n-1): 0