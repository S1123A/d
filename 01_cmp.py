def knapsack_dp(weights, profits, capacity, n):
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    profits[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


def greedy_knapsack(weights, profits, capacity, n):
    items = []

    for i in range(n):
        ratio = profits[i] / weights[i]
        items.append((ratio, weights[i], profits[i]))

    items.sort(reverse=True)

    total_profit = 0

    for ratio, weight, profit in items:
        if weight <= capacity:
            capacity -= weight
            total_profit += profit

    return total_profit


weights = [10, 20, 30]
profits = [60, 100, 120]
capacity = 50
n = len(weights)

dp_result = knapsack_dp(weights, profits, capacity, n)
greedy_result = greedy_knapsack(weights, profits, capacity, n)

print("Weights:", weights)
print("Profits:", profits)
print("Capacity:", capacity)

print("\n0/1 Knapsack Maximum Profit:", dp_result)
print("Greedy Method Maximum Profit:", greedy_result)