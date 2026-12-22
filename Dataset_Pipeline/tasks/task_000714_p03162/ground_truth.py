    for i in range(n):
        x, y, z = map(int, input().split())
        if not i:
            d1[i] = x
            d2[i] = y
            d3[i] = z
            continue

        d1[i] = max(d2[i-1], d3[i-1]) + x
        d2[i] = max(d1[i-1], d3[i-1]) + y
        d3[i] = max(d1[i-1], d2[i-1]) + z
