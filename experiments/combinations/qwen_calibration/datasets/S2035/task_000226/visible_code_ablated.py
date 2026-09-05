def input():  
def list2d(a, b, c):      
def list3d(a, b, c, d):         
def list4d(a, b, c, d, e):            
def ceil(x, y=1):  
def INT():  
def MAP():  
def LIST(N=None):          
def Yes(): 
def No(): 
def YES(): 
def NO(): 
sys.setrecursionlimit()
class SparseTable:
    def __init__(self, A, func):
        
        
        
            
        
          
            
            
                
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
            
              
        
        [MASK]
    def build_lcp(self):
          
          
            
        
        
            
            if h > 0:
                
                if self.S[j+h] != self.S[i+h]:
                    
                
            
        
    def getLCP(self, i, j):
         

sa.build_lcp()
        
        
