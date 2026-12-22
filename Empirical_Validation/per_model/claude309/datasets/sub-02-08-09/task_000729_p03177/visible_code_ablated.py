
import sys
import numpy as np

sys.setrecursionlimit()



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, K, X):
       
    while K:
        if K & 1:
              
              
          
          
          
    return powK.sum() % MOD


def main():
        input()
      read()
       
    print(solve(N, K, X))




def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    6
    """




def test_T2():
    """
    >>> as_input(T2)
    >>> main()
    3
    """




def test_T5():
    """
    >>> as_input(T5)
    >>> main()
    957538352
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
      
      

    [MASK]

    main()