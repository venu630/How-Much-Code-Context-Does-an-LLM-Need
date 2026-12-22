
from collections import defaultdict
from heapq import heappush, heappop
import sys

sys.setrecursionlimit(10**6)



    print(*x, file=sys.stderr)


    "void()"
    pass


    v = 0
    e = 0
    N = int(input())
    for i in range(N):
        v += (N - i) * (i + 1)

    for i in range(N - 1):
        v1, v2 = sorted(map(int, input().split()))
        v1 -= 1
        v2 -= 1
        e += (N - v2) * (v1 + 1)

    debug(": e, v", e, v)
    print(v - e)




    """
    >>> as_input(T1)
    >>> main()
    7
    """




    """
    >>> as_input(T2)
    >>> main()
    113
    """


    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
    f = io.StringIO(s.strip())

         f.readline() 

         f.read() 


    print("compiling")
    from numba.pycc import CC
    cc = CC('my_module')
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    input = sys.stdin.buffer.readline
    read = sys.stdin.buffer.read

    [MASK]

    main()