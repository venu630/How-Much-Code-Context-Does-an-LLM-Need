for i in range(r_100):
    if checker[2] != -1 and checker[2] != i: continue

    for j in range(r_10):
        if n < 2 and j > 0: continue
        if checker[1] != -1 and checker[1] != j: continue

        for k in range(10):
            if n < 2 and k == 0: continue
            if checker[0] != -1 and checker[0] != k: continue

            ans = 100*i + 10*j + k
            flg_break = True
            break

        if flg_break:
            break
    if flg_break:
        break
