

def input(): return .strip()
def list2d(a, b, c): return [[c]*b for i in range(a)]
def list3d(a, b, c, d): return [[[d]*c for j in range(b)]for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e]*d for j in range(c)]for j in range(b)]for i in range(a)]
def ceil(x, y=1): return int(-(-x//y))
def INT(): return int()
def MAP(): return map(int,.split())
def LIST(N=None): return list(MAP())if N is None else [INT()for i in range(N)]
def Yes(): 
def No(): 
def YES(): 
def NO(): 
sys.setrecursionlimit()
INF = float('inf')
MOD = 10 ** 9 + 7

class SparseTable:

    def __init__(self, A, func):
        
        
        
            
        
          

            
            
                
        
    def get(self, l, r):
        """ 区間[l,r)でのmin,maxを取得 """

        
        return self.func(self.dat[a][l],self.dat[a][r-(1<<a)])

class SuffixArray:

    def __init__(self, S):
        
        
        
          
          
          
        self.build_sa()


    def compare_sa(self, i, j):
        if self.rank[i] == self.rank[j]: 
        elif self.rank[i] < self.rank[j]: 
        else: 
          
          
        if ri == rj: 
        elif ri < rj: 
        else: 
        return res1 or res2

    def build_sa(self):

            
              
    
        
        [MASK]
    
    def build_lcp(self):

          
          
            
        
        
            

            if h > 0:
                
                if self.S[j+h] != self.S[i+h]:
                    break
                
            

        
    
    def getLCP(self, i, j):
        return self.st.get(min(self.rsa[i],self.rsa[j]),max(self.rsa[i],self.rsa[j]))

N = INT()
S=

sa = SuffixArray(S)
sa.build_lcp()

ans = 0
        
        
