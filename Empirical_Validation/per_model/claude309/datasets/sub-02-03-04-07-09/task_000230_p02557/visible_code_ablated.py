from heapq import heappush, heappop
import sys
sys.setrecursionlimit(10**6)



    print(*x, file=sys.stderr)


    acount = [0] * (N + 10)
    bcount = [0] * (N + 10)
    for i in range(N):
        acount[AS[i]] += 1
        bcount[BS[i]] += 1

    overlap = []
    queue = []
    for i in range(N + 10):
            print("No")
            
            overlap.append(i)
            heappush(queue, (- acount[i] - bcount[i], i))

    debug("queue", queue)
    ret = []
    for i in range(N):
        cx, x = heappop(queue)
        [MASK]

    print("Yes")
    print(*ret, sep=" ")


    N = int(input())
    AS = list(map(int, input().split()))
    BS = list(map(int, input().split()))
    solve(N, AS, BS)








    import doctest
    doctest.testmod()
    g = globals()
    for k in sorted(g):
            doctest.run_docstring_examples(g[k], g, name=k)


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