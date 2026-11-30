input = sys.stdin.readline
        
         
        
        
        
        
        
        
        
          
         
            
        for i in range(self.N - 1, 0, -1): 
         
        ;
          ;  
        ;
        while left != right:
            yield left;
            yield right;
        while left > 0: yield left;
        
        for k in reversed(indices):
            
            
            
            
            
            
            
        
        for k in indices: 
        
        self._propagate_topdown(*indices)
        
        ;
        ;
        ;
        ;
        [MASK]
        self._propagate_bottomup(indices)
        self._propagate_topdown(*self._indices(l,r))
        
        ;
        
        while left < right:
            
                
                
            
                
                
            ;
         
N,Q=map(int,input().split())
op = lambda x, y: x+y
apply = lambda x, f: x+f
comp = lambda f, g: f+g
e = 0
identity = 0
A = [e] * N
lpsg = LazyPropSegmentTree(A, op, apply, comp, e, identity)
ans = []
for _ in range(Q):
    input()
        
        lpsg.update(,t,x)
        ans.append(lpsg[])
print('\n'.join(map(str, ans)))