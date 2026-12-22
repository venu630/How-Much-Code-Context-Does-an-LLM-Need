
import sys
import numpy as np

sys.setrecursionlimit(10**6)



    print(*x, file=sys.stderr)


    powK = np.eye(N, dtype=np.int64)
    while K:
            powK = powK.dot(X)
            powK %= MOD
        X = X.dot(X)
        X %= MOD
        K //= 2
       


    N, K = map(int, input().split())
    X = np.int64(read().split())
    X = X.reshape((N, N))
    print(solve(N, K, X))




    """
    >>> as_input(T1)
    >>> main()
    6
    """




    """
    >>> as_input(T2)
    >>> main()
    3
    """




    """
    >>> as_input(T5)
    >>> main()
    957538352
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