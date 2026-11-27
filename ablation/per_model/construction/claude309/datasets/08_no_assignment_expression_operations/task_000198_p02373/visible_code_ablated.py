from math import log2

class LCA:
      
      
      
    
    def init(N, par):
          
            
          
        
        # set depth
        [MASK]
                
          
                  
        
        for i in range(N+1):
              
        
        for i in range(1, t_size):
            for j in range(1, N+1):
                  
                
    def move(v, m):
        # v の m代の祖先
          
        while m:
            if m % 2:   
              
              
        return v
    
    def same(v, u):
        # v　と uのLCA
          
          
        
        if v_d > u_d:
                
                
            
            
        
           
        
        if v == u: return v
        
            
        
        while l < r:
                
            
               
               
            
            if v_p == u_p:   
            else:   
        
        return LCA.move(v, l)
    
    def same2(v, u):
        # v の祖先に u がいるか
        if v == u: return True
        
          
          
        
        if v_d <= u_d: return False
        
        if LCA.move(v, v_d-u_d) == u: return True
        else: return False

N = int(input())
par = [i for i in range(N+1)]

for i in range(N):
       input()

    for j in c[1:]:
          

LCA.init(N, par)

for i in range(int(input())):
        input()
    print(LCA.same(a, b))