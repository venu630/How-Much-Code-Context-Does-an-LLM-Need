    while True:
        count = [0 for i in range(101)]
        for i in P:
            count[i] += 1
        C = []
        for i in P:
            C.append(count[i])
        
        ans += 1

        if P == C:
            break
        else:
            P = C.copy()
