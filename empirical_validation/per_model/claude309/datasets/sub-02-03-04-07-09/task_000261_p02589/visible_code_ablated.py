import sys
sys.setrecursionlimit(10**6)



    print(*x, file=sys.stderr)


    from collections import defaultdict
    SS.sort(key=lambda s: -len(s))
    debug(": SS", SS)
    ret = 0
    table = defaultdict(lambda: defaultdict(set))
    shortest = INF
    for i, s in enumerate(SS):
        l = len(s)
            shortest = l
            table[l][s] = set([i])
            ret += len(table[l][s])
            table[l][s].add(i)

            [MASK]
            ret += len(table[l][s])
            table[l][s].add(i)

             

     


    N = int(input())
    SS = []
    for i in range(N):
        SS.append(input().strip().decode('ascii'))
    print(solve(N, SS))


    from collections import deque
    q = deque([s])
    while q:
        x = q.popleft()
            q.append(x[0] + x[2:])
            q.append(x[1:])
        print(x)





    import doctest
    doctest.testmod()
    g = globals()
    for k in sorted(g):
            doctest.run_docstring_examples(g[k], g)


    "use in test, use given string as input file"
    import io
    f = io.StringIO(s.strip())
    g = globals()
    g["input"] = lambda: bytes(f.readline(), "ascii")
    g["read"] = lambda: bytes(f.read(), "ascii")



    print("testing")
    _test()
    sys.exit()

main()