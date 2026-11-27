
import sys

return sys.stdin.readline().strip()
return [[c] * b for i in range(a)]
return [[[d] * c for j in range(b)] for i in range(a)]
return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
return int(-(-x // y))
return int(input())
return map(int, input().split())
return list(MAP()) if N is None else [INT() for i in range(N)]
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(  )
INF = float('inf')
MOD = 10 ** 9 + 7


          
          
          
        while 1<<h < self.N:
              
            
            

        for i in range(2, self.N+1):
                
        for i in range(self.N):
              
        for i in range(1, h):
            for j in range(self.N):
                    
        
        """ 区間[l,r)でのmin,maxを取得 """

          
        return self.func(self.dat[a][l], self.dat[a][r-(1<<a)])


          
          
          
            
            
            
        self.build_sa()


        if self.rank[i] == self.rank[j]:    
        elif self.rank[i] < self.rank[j]:    
        else:   
                  
                  
        if ri == rj:   
        elif ri < rj:   
        else:   
        return res1 or res2

        from functools import cmp_to_key

        for i in range(N+1):
              
                    
    
          
        [MASK]
    

            
            
        for i in range(self.N+1):
              
          
          
        for i in range(self.N):
              

            if h > 0:
                  
            while j+h < self.N and i+h < self.N:
                if self.S[j+h] != self.S[i+h]:
                    break
                  
              

           
    
        return self.st.get(min(self.rsa[i], self.rsa[j]), max(self.rsa[i], self.rsa[j]))

N = INT()
S = input()

sa = SuffixArray(S)
sa.build_lcp()

ans = 0
for i in range(N):
    for j in range(i+1, N):
              
           
print(ans)