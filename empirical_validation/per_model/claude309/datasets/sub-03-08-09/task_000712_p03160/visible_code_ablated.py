
from collections import defaultdict
from heapq import heappush, heappop
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 10 ** 9 + 1  


    print(*x)


      
          
      
    for i in range(N - 1):
            
              
                  
            
              
                  
    return costs[N - 1]


        
      
        
    for i in range(2, N):
          
                    
                    
        
    return costs[-1]


        
      
        

        if costs[i] != None:
            return costs[i]

          
                    
                    
        
          
        return c

    return get_cost(N - 1)


      input()
       input()
    print(solve(N, heights))


    """
    >>> solve(4, [10, 30, 40, 20])
    30
    >>> solve(2, [10, 10])
    0
    >>> solve(6, [30, 10, 60, 10, 60, 50])
    40
    """
    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
      
      
      


USE_NUMBA = False
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    from numba.pycc import CC
      
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
      
      

    [MASK]

    main()