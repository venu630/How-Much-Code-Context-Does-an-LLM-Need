    for i in range(1 << n):
        tmp = 0
        x = S[0]
        for j in range(n):
            if (i >> j) & 1:
                tmp += int(x)
                x = S[j + 1]
            else:
                x = x + S[j + 1]
        tmp += int(x)
        ans += tmp
