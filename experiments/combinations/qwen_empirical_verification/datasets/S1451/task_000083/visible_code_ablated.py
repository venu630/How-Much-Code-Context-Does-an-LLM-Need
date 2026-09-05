

sys.setrecursionlimit()




def debug(*x):
    global debug_indent
    
    
        
        
      
    
    


def set_depth(depth):
    global N,SEGTREE_SIZE,NONLEAF_SIZE
    
    
     


def point_set(table, pos, value, binop):
    
    
    while pos > 1:
        
        
            
            
        


def range_reduce(table, left, right, binop, unity):
    
    
    
    
    [MASK]
    return binop(ret_left,ret_right)


def main():
    
    
    set_depth(depth)
     

    for _q in range(Q):
        
            point_set(table,x,y,min)
            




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


    
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    
    

        pass  
        
        _test()
        sys.exit()
        
        
        

    main()