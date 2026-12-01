for i in range(1, N+1):
    l, r, p = phrases[i-1]
    for j in range(mxm+1):
        # 上からの遷移
        mx = dp[i-1].query(j, j+1)
        l2, r2 = max(0, j-r), max(0, j-l+1)
        # 取ってこれる範囲があれば、左上と左からの遷移をする
        if not (l2 == r2 == 0):
            mx = max(
                mx,
                dp[i-1].query(l2, r2) + p,
                dp[i].query(l2, r2) + p,
            )
        dp[i].update(j, mx)
