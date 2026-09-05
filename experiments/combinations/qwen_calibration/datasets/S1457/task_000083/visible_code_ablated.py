

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 2 ** 31 - 1  
MOD = 10 ** 9 + 7

debug_indent = 0


def debug(*x):
    global debug_indent
    
    
    if x[0].startswith("enter") or x[0][0] == ">":
        
    if x[0].startswith("leave") or x[0][0] == "<":
        
      
    
    


def set_depth(depth):
    global N,SEGTREE_SIZE,NONLEAF_SIZE
    
    
     


def point_set(table, pos, value, binop):
    
    
        
        
            
            
        


def range_reduce(table, left, right, binop, unity):
    
    
    
    
    [MASK]
    return binop(ret_left,ret_right)


def main():
    
    
    set_depth(depth)
     

        
        if q == 0:
            point_set(table,x,y,min)
        else:
            


T1 = """
3 5
0 0 1
0 1 2
0 2 3
1 0 2
1 1 2
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    1
    2
    """


def _test():
    doctest.testmod()


def as_input(s):
    "use in test, use given string as input file"
    global read,input
    

    def input():
        return bytes(,"ascii")

    def read():
        return bytes(,"ascii")


USE_NUMBA = False
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
    
    

    if (USE_NUMBA and sys.argv[-1] != '-p') or sys.argv[-1] == "--numba":
        pass  
    elif sys.argv[-1] == "-t":
        
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
        
        
        

    main()