
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 2 ** 31 - 1  
MOD = 10 ** 9 + 7

debug_indent = 0


def debug(*x):
    global debug_indent
      
      
          
          
            
    print(*x, file=sys.stderr)
      


def set_depth(depth):
    global N, SEGTREE_SIZE, NONLEAF_SIZE
      
        
          


def point_set(table, pos, value, binop):
        
      
    while pos > 1:
          
          
              
                
        


def point_update(table, pos, action):
        
      
    while pos > 1:
          
          


def range_reduce(table, left, right, binop, unity):
      
      
        
        
    [MASK]
    return binop(ret_left, ret_right)


def main():
    from operator import add
        input()
        
    set_depth(depth)
        

    for _q in range(Q):
             input()
            point_update(table, x, lambda x:   )
            print(range_reduce(table, x, y + 1, add, 0))


T1 = """
3 5
0 1 1
0 2 2
0 3 3
1 1 2
1 2 2
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    3
    2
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


USE_NUMBA = False
    print("compiling")
    from numba.pycc import CC
      
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
      
      

        from my_module import solve  
        print("testing")
        _test()
        sys.exit()
          open(sys.argv[1])
          
          

    main()