if __name__ == '__main__':
    indatas = []
    while True:
        n, x = map(int, input().split())
        if n == 0 and x == 0:
            break
        indatas.append((n, x))
    for data in indatas:
        n, x, ans = data[0], data[1], 0
        for i in range(1, n+1):
            for j in range(i, n+1):
                if i == j:
                    continue
                k = x - i - j
                if k <= i or k <= j:
                    continue
                if k <= 0 or k > n:
                    continue
                ans += 1
        print(ans)
