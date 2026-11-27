    for i in range(MAX):
        n = d[i]
        a = int(str(n)[-1])
        if a != 0:
            d.append(n * 10 + (a - 1))
        d.append(n * 10 + a)
        if a != 9:
            d.append(n * 10 + (a + 1))
        if len(d) >= K:
            print(d[K - 1])
            return
