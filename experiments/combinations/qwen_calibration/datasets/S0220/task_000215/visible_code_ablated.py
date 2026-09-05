import heapq

        
            self.que.append()
        heapq.heapify(self.que)

         

        heapq.heappush(self.que,)

         

#####segfunc#####
     
#################

#####ide_ele#####
ide_ele = 10**15
#################

          
          
          
              
              

                

                     

          
          
                   
              

          

          
          
                   
                  
                     
              
              
         

import sys

input=sys.stdin.readline

N=int(input())
beam=[tuple(map(int,input().split())) for i in range(N)]
beam.sort(key=lambda x:x[1])
data=[min(0,beam[i][0]-beam[i][1]) for i in range(N)]
    

cummin=[beam[i][1] for i in range(N)]
        

    

             
             

    
    
    
            
                que.pop()
                que.push(beam[i][0])
                
            que.push(beam[i][0])
            
            
            
                 
     

start=0
end=N
    
        
        

    exit(print(0,1))

m=start
ans=[0,1]
que=Heapq([])
cnt=0
S=0
        [MASK]
            
            
                
                    

    
    
    
    
    
    
    
    
            
            
                heapq.heappop(que)
                heapq.heappush(trash,val)
                
                heapq.heappush(que,(,i))
                
                
                heapq.heappush(trash,beam[i][0])
            heapq.heappush(que,(,i))
            
            
            
                
                    
                    
                
                
            

    
    
            
            
                
                
                    
            
            
            
                
                
                    
            
            
                
                
                    
                
                
                    
                    
                        
                
                
                
                
                    
                    
                        
                
                
                    
                    
                        
                
                
                    
                    
                        
                    
                    
                    
                    
                        
                        
                            
                    
                    
                        
                        
                            
        
        
            
                
    
            
                
                
                    

p,q=ans
res=[q*m+p,N*q]
from math import gcd
g=gcd(res[0],res[1])
print(res[0]//g,res[1]//g)