readline = sys.stdin.readline
        
        
        
        
        
         
              
            for i in range(self.N0-1, -1, -1):
                
             
        """
        TO WRITE
        """
        
          
        
        
        
        for i in range(self.N0.bit_length()):
             
             
            
        
        
        
        for j in range(c):
            
            
        
        
        
        for j in range(1, c+1):
             
                
            
            
                
                
                
                
            
        
        
        self._descend()
        self._descend()
        
        
        while L < R:
                
                
                
                
            
            
         
        
        
        
        
        self._descend(Li)
        self._descend()
        [MASK]
        self._ascend(Li)
        self._ascend()
MOD = 998244353
     
     
N,Q=map(int,readline().split())
A=list(map(int,readline().split()))
T = Lazysegtree(A, fx, 0, fm, initialize = True)
Ans = []
for _ in range(Q):
    readline()
        
        T.operate(l,r, (b,c))
        
        Ans.append(T.query(l,r))
print('\n'.join(map(str, Ans)))