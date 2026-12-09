def nussinov(seq):
    n = len(seq)
    pairs = {"AU", "UA", "GC", "CG"}

    dp = [[0] * n for _ in range(n)]

    for length in range(5, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

            if seq[i] + seq[j] in pairs:
                dp[i][j] = max(dp[i][j], dp[i + 1][j - 1] + 1)

            for k in range(i, j):
                dp[i][j] = max(dp[i][j], dp[i][k] + dp[k + 1][j])

    result = []

    def traceback(i, j):
        if j - i < 4:
            return

        if dp[i][j] == dp[i + 1][j]:
            traceback(i + 1, j)

        elif dp[i][j] == dp[i][j - 1]:
            traceback(i, j - 1)

        elif seq[i] + seq[j] in pairs and dp[i][j] == dp[i + 1][j - 1] + 1:
            result.append((i + 1, j + 1))
            traceback(i + 1, j - 1)

        else:
            for k in range(i, j):
                if dp[i][j] == dp[i][k] + dp[k + 1][j]:
                    traceback(i, k)
                    traceback(k + 1, j)
                    break

    traceback(0, n - 1)

    return sorted(result)


seq = input().strip().upper()
result = nussinov(seq)

print(*(pos for pair in result for pos in pair))