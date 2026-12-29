def fractional_knapsack(budget, investments):

    investments.sort(key=lambda x: x[2] / x[1], reverse=True)

    total_return = 0

    for name, cost, profit in investments:

        if budget >= cost:
            budget -= cost
            total_return += profit
            print(name, "-> Full Investment")

        else:
            fraction = budget / cost
            total_return += profit * fraction

            print(name, "->", round(fraction * 100, 2), "% Investment")

            budget = 0
            break

    return total_return


investments = [
    ("Investment A", 10000, 2000),
    ("Investment B", 20000, 5000),
    ("Investment C", 30000, 9000)
]

budget = 50000

print("Total Budget:", budget)

result = fractional_knapsack(budget, investments)

print("Maximum Expected Return:", result)