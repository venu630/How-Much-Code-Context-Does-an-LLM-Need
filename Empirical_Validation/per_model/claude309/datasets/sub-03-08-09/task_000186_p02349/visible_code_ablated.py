import sys
input = sys.stdin.readline

          
            
            
           
           
           
           
           
           
              
    
        return self.fold(i, i+1)
    
                    
        for i in range(self.N - 1, 0, -1):        
        return tree
    
            ;     
            ;     
          ;   
        while left != right:
            if left > right: yield left;   
            else: yield right;   
        while left > 0: yield left;   
    
                  
        for k in reversed(indices):
              
            if x == identity: continue
                   
                   
                   
                   
               

            
        for k in indices:        

           
        self._propagate_topdown(*indices)
        
                  
        
            ;     
        if left & 1:    ;   
        if right & 1:   ;    
          ;   
        [MASK]
        self._propagate_bottomup(indices)
    
        self._propagate_topdown(*self._indices(l, r))
        
                
        
            ;     
            
        while left < right:
            if left & 1: 
                   
                  
            if right & 1: 
                  
                   
              ;   
        return op(L, R)

N, Q = map(int, input().split())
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
    if t == 0:
            
        lpsg.update(, t, x)
    else:
        ans.append(lpsg[])
print('\n'.join(map(str, ans)))