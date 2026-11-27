import sys
readline = sys.stdin.readline
class Lazysegtree:
    def __init__(self, A, fx, ex, fm, initialize = True):
        #作用の単位元をNoneにしている
        #fa(operator, idx)の形にしている、data[idx]の長さに依存する場合などのため
          
          
          
          
          
          
        if initialize:
                    
            for i in range(self.N0-1, -1, -1):
                    
        else:
              
    
    def fa(self, ope, idx):
        """
        TO WRITE
        """
          
        return ope[0]*self.data[idx] + (self.N0>>(k-1))*ope[1]
        
    
    def __repr__(self):
          
          
          
        for i in range(self.N0.bit_length()):
                 
                 
              
        return '\n'.join((s, l))
    
    def _ascend(self, k):
            
          
        for j in range(c):
                
               
            
    def _descend(self, k):
            
          
          
        for j in range(1, c+1):
                  
            if self.lazy[idx] is None:
                continue
                
               
            if self.lazy[2*idx] is not None:
                   
            else:
                  
            if self.lazy[2*idx+1] is not None:
                   
            else:
                  
              
            
            
    def query(self, l, r):
          
          
        self._descend(  )
        self._descend(  )
        
          
                                                                             

        while L < R:
            if R & 1:
                  
                   
            if L & 1:
                   
                  
              
              
        return self.fx(sl, sr)
    
    def operate(self, l, r, x):
          
          

            
            
        self._descend(Li)
        self._descend()
        
        [MASK]
        
        self._ascend(Li)
        self._ascend()

MOD = 998244353
def fx(x, y):
    return (x+y)%MOD
def fm(o, p):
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