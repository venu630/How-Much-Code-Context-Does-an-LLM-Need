

def input():  sys.stdin.readline()
def list2d(a, b, c):      
def list3d(a, b, c, d):         
def list4d(a, b, c, d, e):            
def ceil(x, y=1):  
def INT():  input()
def MAP():  input()
def LIST(N=None):          
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit()

class SparseTable:

    def __init__(self, A, func):
        
        
        
        while 1<<h < self.N:
            
        
          

        for i in range(2, self.N+1):
            
        for i in range(self.N):
            
        for i in range(1, h):
            for j in range(self.N):
                
        
    def get(self, l, r):
        """ 区間[l,r)でのmin,maxを取得 """

        
         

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
           

    def build_sa(self):

        for i in range(N+1):
            
              
    
        
        [MASK]
    
    def build_lcp(self):

          
          
        for i in range(self.N+1):
            
        
        
        for i in range(self.N):
            

            if h > 0:
                
            while j+h < self.N and i+h < self.N:
                if self.S[j+h] != self.S[i+h]:
                    
                
            

        
    
    def getLCP(self, i, j):
         

input()

sa.build_lcp()

for i in range(N):
    for j in range(i+1, N):
        
        
print(ans)