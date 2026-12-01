    while True:
        flag = False
        for s,t in col_patterns:
            resp = question(S + s + '\n' + T + t).rstrip()
            if resp == 'T':
                flag = True
                S = S + s
                T = T + t
                break
            elif resp == 'end':
                exit()
        if not flag:
            return S,T
