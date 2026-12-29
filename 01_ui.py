def knapsack(weights, profits, capacity, n):

    dp = [[0 for j in range(capacity + 1)]
          for i in range(n + 1)]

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


n = int(input("Enter number of items: "))

weights = []
profits = []

for i in range(n):
    w = int(input("Enter weight of item: "))
    p = int(input("Enter profit of item: "))

    weights.append(w)
    profits.append(p)

capacity = int(input("Enter knapsack capacity: "))

result = knapsack(weights, profits, capacity, n)

print("Maximum Profit:", result)