import sys
input = sys.stdin.readline

class LazyPropSegmentTree:
    def __init__(self, lst, op, apply, comp, e, identity):
          
            
            
           # binary operation of elements
           # function to apply to an element
           # composition of functions
           # identity element w.r.t. op
           # identity element w.r.t. comp
           # self.v is set to be 1-indexed for simplicity
              
    
    def __getitem__(self, i):
        return self.fold(i, i+1)
    
    def _build(self, lst):
        # construction of a tree
        # total 2 * self.N elements (tree[0] is not used)
                    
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
    
    # propagate self.lazy and self.v in a top-down manner
    def _propagate_topdown(self, *indices):
                  
        for k in reversed(indices):
              
            if x == identity: continue
                   
                   
                   
                   
               # propagated

    # propagate self.v in a bottom-up manner
    def _propagate_bottomup(self, indices):
            
        for k in indices:        

    # update for the query interval [l, r) with function x
    def update(self, l, r, x):
           
        self._propagate_topdown(*indices)
        
                  
        
        # update self.v and self.lazy for the query interval [l, r)
            ;     
        if left & 1:    ;   
        if right & 1:   ;    
          ;   
        [MASK]
        self._propagate_bottomup(indices)
    
    # returns answer for the query interval [l, r)
    def fold(self, l, r):
        self._propagate_topdown(*self._indices(l, r))
        
                
        
        # calculate the answer for the query interval [l, r)
            ;     
            
        while left < right:
            if left & 1: # self.v[left] is the right child
                   
                  
            if right & 1: # self.v[right-1] is the left child
                  
                   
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