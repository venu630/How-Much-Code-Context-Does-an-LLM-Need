import sys
from heapq import heappop, heappush


def min_cost_flow(links, s, t, flow, n, n2, INF, REV):
      
      

          # to adjust negative edge for dijkstra
        
        

    while remain:
            
          
             # (cost, v, (p, v_idx_in_p))
        [MASK]

        # print(potentials)
        # print(predecessors)
        # print(distances)

        # if distances[t] == INF:
        #     return -1

        # potentials = list(map(sum, zip(potentials, distances)))
        for i in range(n + 1, n2):
              

        # path = [t]
          
          
        while v != s:
              
              
              
               
              
            # path.append(p)
        # path.reverse()
        # print(path, min_cap)
          
        while v != s:
              
              
              
              
            if v != t:
                  
              
          
                
    return ans


n = int(input())
lines = sys.stdin.readlines()
flow = 0
INF = 10 ** 18
REV = 10 ** 9
n2 = 2 * n + 6
t = 2 * n + 1
links = [[] for _ in range(n2)]  # [[tgt_node, capacity, unit_cost, idx_in_tgt], ]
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