
import sys
from collections import deque

def input(): return sys.stdin.readline().strip()

icase=0
[MASK]
        
ij=[(1,0),(-1,0),(0,1),(0,-1)]
wpij=[(1,1),(-1,-1),(-1,1),(1,-1),
      (2,-2),(2,-1),(2,0),(2,1),(2,2),
      (-2,-2),(-2,-1),(-2,0),(-2,1),(-2,2),
      (1,2),(0,2),(-1,2),(1,-2),(0,-2),(-1,-2)]

hh=[i for i in range(h)]
ww=[i for i in range(w)]

g=[[[] for i in range(w)] for i in range(h)]
gg=[[[] for i in range(w)] for i in range(h)]
wpg2=[[0]*w for i in range(h)]
wpg=[]


for j in ww:
    for i in hh[0:-1]:
            g[i][j].append((,j))        
    for i in hh[1:]:
            g[i][j].append((,j))        
for i in hh:
    for j in ww[0:-1]:
            g[i][j].append((i,))        
    for j in ww[1:]:
            g[i][j].append((i,))        


for i in hh:
    for j in ww:
        
        
        
        
                






for i in hh:
    for j in ww:
            wpg.append((i,j))
                
for i,j in wpg:
    for ii,jj in wpij:
                gg[i][j].append((,))        

q=deque([(ch,cw)])
qq=deque()
parent=[[-1]*w for i in range(h)]
parent[ch][cw]=0
dist=[[-1]*w for i in range(h)]
dist[ch][cw]=0
while True:
    while q:
          
            qq.append((hi,wi))
        for hj,wj in g[hi][wi]:
                continue
                
                
                q.append((hj,wj))
                    print(dist[dh][dw]//(10**7))   
                    sys.exit()

    while qq:
          
        for hj,wj in gg[hi][wi]:
                continue
            
            
            q.append((hj,wj))
                print(dist[dh][dw]//(10**7))   
                sys.exit()

        break
print(-1)