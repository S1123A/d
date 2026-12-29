def matrix_chain(p, n):
    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for length in range(2, n):
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (dp[i][k] + dp[k + 1][j] +
                        p[i - 1] * p[k] * p[j])

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    return dp, split


def print_order(split, i, j):
    if i == j:
        print("A" + str(i), end="")
    else:
        print("(", end="")
        print_order(split, i, split[i][j])
        print_order(split, split[i][j] + 1, j)
        print(")", end="")


p = [10, 20, 30, 40, 30]
n = len(p)

dp, split = matrix_chain(p, n)

print("Optimal Parenthesization:")
print_order(split, 1, n - 1)

print("\nMinimum Scalar Multiplications:", dp[1][n - 1])