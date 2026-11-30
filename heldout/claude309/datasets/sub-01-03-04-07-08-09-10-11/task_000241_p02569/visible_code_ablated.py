input=lambda:sys.stdin.readline().rstrip()
        
        
        
        
        
        
        [MASK]
        for i in range(self.n - 1, 0, -1):
            
          
        
        
        
        while i:
            
            
         
        
        while i:
            
            
        
        
        
        
        
        for h in range(H, 0, -1):
            self.propagate()
        for i in range(1, self.n):
            self.propagate(i)
        
        
          
        self.propagate_above(l0)
        self.propagate_above(r0)
        
        
        while l < r:
                
                
                
                
            
            
         
        
        self.propagate_above(i)
         
        
        
          
        self.propagate_above(l0)
        self.propagate_above(r0)
        while l < r:
                
                
                
                
            
            
        self.calc_above(l0)
        self.calc_above(r0)
         
        
        
        while 1:
            while l % 2 == 0:
                
                while l < self.n:
                    
                        
                        
                 
            
            
            
         
         
        
        
        while 1:
            
            while r > 1 and r % 2:
                
                while r < self.n:
                    
                        
                        
                 
            
            
         
        
        print("X =", [self.calc(i) for i in range(self.n, self.n * 2)])
f = lambda x, y: (x[0] + y[0] + x[2] * y[1], x[1] + y[1], x[2] + y[2])
g = lambda x, a, s: (x[1] * x[2] - x[0], x[2], x[1]) if a else x
h = lambda a, b: a ^ b
unitX = (0, 0, 0)
unitA = 0
N,Q=map(int,input().split())
A= [(0,1,0)if int(a)==0else (0,0,1)for a in input().split()]
st = LazySegmentTree(A, unitX, unitA, f, g, h)
for _ in range(Q):
    input()
        st.operate_range(,r,1)
        print(st.getrange(l - 1, r)[0])