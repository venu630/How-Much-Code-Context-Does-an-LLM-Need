import sys
   sys.stdin.readline()
 
        self.f = f 
        self.g = g 
        self.h = h 
        self.unitX = unitX
        self.unitA = unitA
        self.f = f
        [MASK]
    
        for i in range(self.n - 1, 0, -1):
            self.size[i] = self.size[i*2] + self.size[i*2|1]
        
        self.A = [unitA] * (self.n * 2)
        
        i += self.n
        self.X[i] = x
        i >>= 1
        while i:
            self.X[i] = self.f(self.X[i*2], self.X[i*2|1])
            i >>= 1
    
           
    
        i >>= 1
        while i:
            self.X[i] = self.f(self.calc(i*2), self.calc(i*2|1))
            i >>= 1
    
        self.X[i] = self.g(self.X[i], self.A[i], self.size[i])
        self.A[i*2] = self.h(self.A[i*2], self.A[i])
        self.A[i*2|1] = self.h(self.A[i*2|1], self.A[i])
        self.A[i] = self.unitA
        
        H = i.bit_length()
        for h in range(H, 0, -1):
            self.propagate(i >> h)
    
        for i in range(1, self.n):
            self.propagate(i)
    
        l += self.n
        r += self.n
        l0, r0 = l // (l & -l), r // (r & -r) - 1
        self.propagate_above(l0)
        self.propagate_above(r0)
        
        al = self.unitX
        ar = self.unitX
        while l < r:
                al = self.f(al, self.calc(l))
                l += 1
                r -= 1
                ar = self.f(self.calc(r), ar)
            l >>= 1
            r >>= 1
          
    
        i += self.n
        self.propagate_above(i)
         
    
        l += self.n
        r += self.n
        l0, r0 = l // (l & -l), r // (r & -r) - 1
        self.propagate_above(l0)
        self.propagate_above(r0)
        while l < r:
                self.A[l] = self.h(self.A[l], a)
                l += 1
                r -= 1
                self.A[r] = self.h(self.A[r], a)
            l >>= 1
            r >>= 1
        
        self.calc_above(l0)
        self.calc_above(r0)
    
         
        l += self.n
        s = self.unitX
        while 1:
            while l % 2 == 0:
                l >>= 1
                while l < self.n:
                    l *= 2
                        s = self.f(s, self.calc(l))
                        l += 1
                   
            s = self.f(s, self.calc(l))
            l += 1
            
         
    
         
        r += self.n
        s = self.unitX
        while 1:
            r -= 1
            while r > 1 and r % 2:
                r >>= 1
                while r < self.n:
                    r = r * 2 + 1
                        s = self.f(self.calc(r), s)
                        r -= 1
                     
            s = self.f(self.calc(r), s)
            
         
    
        X = self.X
        print("X =", [self.calc(i) for i in range(self.n, self.n * 2)])

    input()
                input()

for _ in range(Q):
    t, l, r = map(int, input().split())
        st.operate_range(l - 1, r, 1)
        print(st.getrange(l - 1, r)[0])