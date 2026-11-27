
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 10 ** 9 + 1  
MOD = 10 ** 9 + 7


    print(*x, file=sys.stderr)


          
    for i in range(XS[0] + 1):
          

    for i in range(1, N):
          
              
              
          
        for j in range(K + 1):
              
              

        [MASK]
          

    return table[K]


        input()
       input()

    print(solve(N, K, XS))


T1 = """
3 4
1 2 3
"""


    """
    >>> as_input(T1)
    >>> main()
    5
    """


T2 = """
1 10
9
"""


    """
    >>> as_input(T2)
    >>> main()
    0
    """


T3 = """
2 0
0 0
"""


    """
    >>> as_input(T3)
    >>> main()
    1
    """


T4 = """
4 100000
100000 100000 100000 100000
"""




    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
      

        return bytes(f.readline(), "ascii")

        return bytes(f.read(), "ascii")


USE_NUMBA = False
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    from numba.pycc import CC
      
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
      
      

    if (USE_NUMBA and sys.argv[-1] != '-p') or sys.argv[-1] == "--numba":
        from my_module import solve  
    elif sys.argv[-1] == "-t":
        print("testing")
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
          open(sys.argv[1])
          
          

    main()