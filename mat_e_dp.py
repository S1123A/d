def matrix_chain(p, n):
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n):
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (dp[i][k] + dp[k + 1][j] +
                        p[i - 1] * p[k] * p[j])

                dp[i][j] = min(dp[i][j], cost)

        print("\nDP Table after chain length", length - 1)
        for row in dp:
            print(row)

    return dp[1][n - 1]


p = [10, 20, 30, 40, 30]
n = len(p)

result = matrix_chain(p, n)

print("\nMinimum Scalar Multiplications:", result)