import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

return [int(x) for x in sys.stdin.readline().split()]
return [int(x)-1 for x in sys.stdin.readline().split()]
return [float(x) for x in sys.stdin.readline().split()]
return sys.stdin.readline().split()
return int(sys.stdin.readline())
return float(sys.stdin.readline())
return input()
return print(s, flush=True)


      

              
          
          
        for s in ss:
                  
            if len(s) > 1:
                nz.add(s[0])
          
          
            
        for c,i in zip(sorted(list(cs), key=lambda x: 0 if x in nz else 1), range(l)):
            if c in nz:
                nz.add(i)
              
        for s in ss[:-1]:
              
            for c in s[::-1]:
                  
                  
          
        for c in ss[-1][::-1]:
              
              
          
            
            
          
          
        for _a in itertools.combinations(range(1, 10), al):
              
              
            for a in itertools.permutations(_a, al):
                  
                for i in range(al):
                        
                  
                        
            for b in itertools.permutations(_b, bl):
                  
                for i in range(bl):
                        
                  
              
               
              
              
                
            [MASK]
                   
            
            
        if al == 0 or bl < 2:
                    
            for a in itertools.permutations(range(1, 10), l-1):
                  
                for i in range(l-1):
                        
                    
                for zi in zl:
                    while zz > zi:
                          
                            
                    if tw == 0:
                          
        else:
              
              
                    
            for _a in itertools.combinations(range(1, 10), al):
                  
                  
                for a in itertools.permutations(_a):
                      
                    for i in range(al):
                            
                      
                            
                        
                for b in itertools.permutations(_b, bl-1):
                      
                    for i in range(bl-1):
                            
                        
                    for zi in zl:
                        while zz > zi:
                              
                                
                          
                  
                   
                  
                  
                    
                while ai < aal and bi < bal:
                        
                    if t == 0:
                            
                          
                          
                    elif t < 0:
                          
                    else:
                          
        return r

    while True:
          
        if n == 0:
            break
        rr.append(f(n))

    return '\n'.join(map(str, rr))



print(main())