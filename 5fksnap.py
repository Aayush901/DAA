def fractional_knapsack(capacity, items):

    items.sort(key=lambda x: x[1] / x[0], reverse=True)

    total_profit = 0.0

    for weight, value in items:

        if capacity >= weight:
            capacity -= weight
            total_profit += value

        else:
            fraction = capacity / weight
            total_profit += value * fraction
            break

    return total_profit

items = [(10, 60), (20, 100), (30, 120)]
capacity = 50

max_profit = fractional_knapsack(capacity, items)

print("Maximum Profit:", max_profit)