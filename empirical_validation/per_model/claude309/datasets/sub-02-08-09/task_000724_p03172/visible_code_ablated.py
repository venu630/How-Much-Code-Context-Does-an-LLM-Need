
import sys

sys.setrecursionlimit()



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, K, XS):
          
    for i in range(XS[0] + 1):
          

    for i in range(1, N):
          
              
              
          
        for j in range(K + 1):
              
              

        [MASK]
          

    return table[K]


def main():
        input()
       input()

    print(solve(N, K, XS))




def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    5
    """




def test_T2():
    """
    >>> as_input(T2)
    >>> main()
    0
    """




def test_T3():
    """
    >>> as_input(T3)
    >>> main()
    1
    """






def _test():
    import doctest
    doctest.testmod()


def as_input(s):
    "use in test, use given string as input file"
    import io
    global read, input
      

    def input():
        return bytes(f.readline(), "ascii")

    def read():
        return bytes(f.read(), "ascii")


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