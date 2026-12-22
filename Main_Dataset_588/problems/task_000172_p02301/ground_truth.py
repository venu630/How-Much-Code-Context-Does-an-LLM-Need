    while True:
        p = F[pi]
        p1 = F[(pi + 1) % N]
        q = F[qi]
        q1 = F[(qi + 1) % N]
        if (p1 - p).cross(q1 - q) >= 0:
            qi = (qi + 1) % N
        else:
            pi = (pi + 1) % N

        best = max(best, (F[pi] - F[qi]).abs2())

        if pi == p0i and qi == q0i:
            break
