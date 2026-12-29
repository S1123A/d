def knapsack(capacity, weights, profits, n):

    dp = [[0 for j in range(capacity + 1)]
          for i in range(n + 1)]

    for i in range(1, n + 1):

        for w in range(1, capacity + 1):

            if weights[i - 1] <= w:

                dp[i][w] = max(
                    profits[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


weights = [10, 20, 30]
profits = [60, 100, 120]

capacity = 50

n = len(weights)

max_profit = knapsack(capacity, weights, profits, n)

print("Maximum Profit:", max_profit)