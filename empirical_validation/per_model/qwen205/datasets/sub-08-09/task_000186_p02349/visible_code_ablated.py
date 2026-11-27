import sys
input = sys.stdin.readline

class LazyPropSegmentTree:
    def __init__(self, lst, op, apply, comp, e, identity):
          
            
            
           
           
           
           
           
           
              
    
    def __getitem__(self, i):
        return self.fold(i, i+1)
    
    def _build(self, lst):
                    
        for i in range(self.N - 1, 0, -1):        
        return tree
    
    def _indices(self, l, r):
            ;     
            ;     
          ;   
        while left != right:
            if left > right: yield left;   
            else: yield right;   
        while left > 0: yield left;   
    
    def _propagate_topdown(self, *indices):
                  
        for k in reversed(indices):
              
            if x == identity: continue
                   
                   
                   
                   
               

    def _propagate_bottomup(self, indices):
            
        for k in indices:        

    def update(self, l, r, x):
           
        self._propagate_topdown(*indices)
        
                  
        
            ;     
        if left & 1:    ;   
        if right & 1:   ;    
          ;   
        [MASK]
        self._propagate_bottomup(indices)
    
    def fold(self, l, r):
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