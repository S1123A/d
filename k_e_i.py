def fractional_knapsack(capacity, items):

    items.sort(key=lambda x: x[2] / x[1], reverse=True)

    total_profit = 0

    for name, weight, value in items:

        if capacity >= weight:
            capacity -= weight
            total_profit += value
            print(name, "-> Full Item")

        else:
            fraction = capacity / weight
            total_profit += value * fraction

            print(name, "->", fraction * 100, "% Item")

            capacity = 0
            break

    return total_profit


items = [
    ("Item 1", 10, 60),
    ("Item 2", 20, 100),
    ("Item 3", 30, 120)
]

capacity = 50

print("Bag Capacity:", capacity)

profit = fractional_knapsack(capacity, items)

print("Maximum Profit:", profit)