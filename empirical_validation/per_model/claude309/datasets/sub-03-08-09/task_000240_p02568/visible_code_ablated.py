import sys
readline = sys.stdin.readline
          
          
          
          
          
          
        if initialize:
                    
            for i in range(self.N0-1, -1, -1):
                    
        else:
              
    
        """
        TO WRITE
        """
          
        return ope[0]*self.data[idx] + (self.N0>>(k-1))*ope[1]
        
    
          
          
          
        for i in range(self.N0.bit_length()):
                 
                 
              
        return '\n'.join((s, l))
    
            
          
        for j in range(c):
                
               
            
            
          
          
        for j in range(1, c+1):
                  
            if self.lazy[idx] is None:
                continue
                
               
            if self.lazy[2*idx] is not None:
                   
            else:
                  
            if self.lazy[2*idx+1] is not None:
                   
            else:
                  
              
            
            
          
          
        self._descend(  )
        self._descend(  )
        
          
                                                                             

        while L < R:
            if R & 1:
                  
                   
            if L & 1:
                   
                  
              
              
        return self.fx(sl, sr)
    
          
          

            
            
        self._descend(Li)
        self._descend()
        
        [MASK]
        
        self._ascend(Li)
        self._ascend()

MOD = 998244353
    return (x+y)%MOD
    return (o[0]*p[0], o[0]*p[1] + o[1])
    

N, Q = map(int, readline().split())
A = list(map(int, readline().split()))

T = Lazysegtree(A, fx, 0, fm, initialize = True)

Ans = []
for _ in range(Q):
       readline()
    if t == '0':
              
        T.operate(l, r, (b, c))
    else:
            
        Ans.append(T.query(l, r))

print('\n'.join(map(str, Ans)))