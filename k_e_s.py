def fractional_knapsack(capacity, items):

    items.sort(key=lambda x: x[2] / x[1], reverse=True)

    total_profit = 0

    print("\nItem Selection Steps:")

    for name, weight, profit in items:

        ratio = profit / weight

        if capacity >= weight:
            capacity -= weight
            total_profit += profit

            print("\nSelected:", name)
            print("Weight:", weight)
            print("Profit:", profit)
            print("Remaining Capacity:", capacity)

        else:
            fraction = capacity / weight
            earned = profit * fraction

            total_profit += earned

            print("\nSelected:", name)
            print("Fraction:", round(fraction, 2))
            print("Profit Earned:", earned)
            print("Remaining Capacity: 0")

            capacity = 0
            break

    print("\nMaximum Profit:", total_profit)


items = [
    ("Item 1", 10, 60),
    ("Item 2", 20, 100),
    ("Item 3", 30, 120)
]

capacity = 50

print("Bag Capacity:", capacity)

fractional_knapsack(capacity, items)