    if X[l] == X[r] == INF:
        raise SystemExit
    elif X[l] != INF and X[r] == INF:
        X[r] = X[l] + d
    elif X[l] == INF and X[r] != INF:
        X[l] = X[r] - d
    else:
        if X[r] - X[l] != d:
            print("No")
            exit()
        else:
            continue
