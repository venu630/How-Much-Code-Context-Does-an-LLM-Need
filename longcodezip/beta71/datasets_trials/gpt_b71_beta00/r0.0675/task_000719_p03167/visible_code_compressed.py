# ... 




def solve_matrix(values, h, w):
    dp = [[0] * (1 + w) for _ in range(1 + h)]
    dp[1][1] = 1
    for i in range(h):
        for j in range(w):
            if i + j != 0 and values[i][j] == ".":
                LOG.debug((i, j, values[i][j]))
                dp[i + 1][j + 1] = (dp[i][j + 1] + dp[i + 1][j]) % MODULO
    LOG.debug("\n".join(map(str, dp)))
    return dp[h][w]




def solve(values, h, w):
    dp = [0] * w
    dp[0] = 1
    [MASK]
    LOG.debug((dp))
    return dp[w - 1]

# ... 






