import sys
input = lambda: sys.stdin.readline().rstrip()
 
class LazySegmentTree():
    def __init__(self, init, unitX, unitA, f, g, h):
           # (X, X) -> X
           # (X, A, size) -> X
           # (A, A) -> A
          
          
          
        [MASK]
    
        for i in range(self.n - 1, 0, -1):
                
        
              
        
    def update(self, i, x):
          
          
          
        while i:
               
              
    
    def calc(self, i):
        return self.g(self.X[i], self.A[i], self.size[i])
    
    def calc_above(self, i):
          
        while i:
               
              
    
    def propagate(self, i):
            
           
           
          
        
    def propagate_above(self, i):
          
        for h in range(H, 0, -1):
            self.propagate(  )
    
    def propagate_all(self):
        for i in range(1, self.n):
            self.propagate(i)
    
    def getrange(self, l, r):
          
          
                      
        self.propagate_above(l0)
        self.propagate_above(r0)
        
          
          
        while l < r:
            if l & 1:
                   
                  
            if r & 1:
                  
                   
              
              
        return self.f(al, ar)
    
    def getvalue(self, i):
          
        self.propagate_above(i)
        return self.calc(i)
    
    def operate_range(self, l, r, a):
          
          
                      
        self.propagate_above(l0)
        self.propagate_above(r0)
        while l < r:
            if l & 1:
                   
                  
            if r & 1:
                  
                   
              
              
        
        self.calc_above(l0)
        self.calc_above(r0)
    
    # Find r s.t. calc(l, ..., r-1) = True and calc(l, ..., r) = False
    def max_right(self, l, z):
        if l >= self.n: return self.n
          
          
        while 1:
            while l % 2 == 0:
                  
            if not z(self.f(s, self.calc(l))):
                while l < self.n:
                      
                    if z(self.f(s, self.calc(l))):
                           
                          
                return l - self.n
               
              
            if l & -l == l: break
        return self.n
    
    # Find l s.t. calc(l, ..., r-1) = True and calc(l-1, ..., r-1) = False
    def min_left(self, r, z):
        if r <= 0: return 0
          
          
        while 1:
              
            while r > 1 and r % 2:
                  
            if not z(self.f(self.calc(r), s)):
                while r < self.n:
                          
                    if z(self.f(self.calc(r), s)):
                           
                          
                return r + 1 - self.n
               
            if r & -r == r: break
        return 0
    
    def debug(self):
          
        print("X =", [self.calc(i) for i in range(self.n, self.n * 2)])

f = lambda x, y: (x[0] + y[0] + x[2] * y[1], x[1] + y[1], x[2] + y[2])
g = lambda x, a, s: (x[1] * x[2] - x[0], x[2], x[1]) if a else x
h = lambda a, b: a ^ b
unitX = (0, 0, 0)
unitA = 0
N, Q = map(int, input().split())
A = [(0, 1, 0) if int(a) == 0 else (0, 0, 1) for a in input().split()]
st = LazySegmentTree(A, unitX, unitA, f, g, h)

for _ in range(Q):
         input()
    if t == 1:
        st.operate_range(  , r, 1)
    else:
        print(st.getrange(l - 1, r)[0])