import sys
from heapq import heappop, heappush


def min_cost_flow(links, s, t, flow, n, n2, INF, REV):
      
      

          
        
        

    while remain:
            
          
             
        [MASK]



        for i in range(n + 1, n2):
              

          
          
        while v != s:
              
              
              
               
              
          
        while v != s:
              
              
              
              
            if v != t:
                  
              
          
                
    return ans


  input()
  sys.stdin.readlines()

for ri, line in enumerate(lines[:n], start=1):
         
      
    links[0].append([ri, rc, 0, 0])
        
          
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, ,   ])
        
          
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, ,   ])
        
          
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, ,   ])
        
          
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, ,   ])

for bi, line in enumerate(lines[n:], start=n + 1):
         
    links[bi].append([t, bc, 0, 0])
        
          
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, ,   ])
        
          
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, ,   ])
        
          
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, ,   ])
        
          
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, ,   ])

print(min_cost_flow(links, 0, t, flow, n, n2, INF, REV))