    while True:
        start_cnt = cnt
        for i in range(n):
            adj_sum = b[i - 1] + b[(i + 1) % n]
            k = (b[i] - a[i]) // adj_sum
            if k > 0:
                b[i] -= k * adj_sum
                cnt += k
            while b[i] - adj_sum >= a[i]:
                b[i] -= (b[i - 1] + b[(i + 1) % n])
                cnt += 1
        if cnt == start_cnt:
            break
