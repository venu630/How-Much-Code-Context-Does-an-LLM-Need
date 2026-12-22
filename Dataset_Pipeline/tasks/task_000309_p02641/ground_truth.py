if __name__ == '__main__':
    X, N = mulinputs()
    ps = set(mulinputs())

    mins = [ [] for _ in range(100)]
    
    m = INF
    for p in range(1,101):
        if p in ps:
            continue
        tmp = abs(X-p)
        if tmp < m:
            m = tmp
            mins[m].append(p)

    mins[m].sort()
    # 出力
    print(mins[m][0])
