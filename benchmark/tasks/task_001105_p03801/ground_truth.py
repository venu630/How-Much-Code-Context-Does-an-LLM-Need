for i in range(N):
    if A[i] - s <= 0:
        continue
    m = A[i]
    # s 以上 m 以下のやつの合計
    p = s
    while keys[ki] <= m:
        ans[i] += (keys[ki] - p) * (N - cnt)
        p = keys[ki]
        cnt += counts[keys[ki]]
        ki += 1

    s = A[i]
