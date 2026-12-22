
import sys
from collections import deque

def input(): return sys.stdin.readline().strip()

[MASK]
        




for j in ww:
    for i in hh[0:-1]:
            g[i][j].append((i+1,j))        
    for i in hh[1:]:
            g[i][j].append((i-1,j))        
for i in hh:
    for j in ww[0:-1]:
            g[i][j].append((i,j+1))        
    for j in ww[1:]:
            g[i][j].append((i,j-1))        


for i in hh:
    for j in ww:
        wpg2[i][j]=1
        wpg2[i][j]=1
        wpg2[i][j]=1
        wpg2[i][j]=1
                






for i in hh:
    for j in ww:
            wpg.append((i,j))
                
for i,j in wpg:
    for ii,jj in wpij:
                gg[i][j].append((i+ii,j+jj))        

while True:
    while q:
        hi,wi = q.popleft()
            qq.append((hi,wi))
        for hj,wj in g[hi][wi]:
                continue
                parent[hj][wj]=(hi,wi)
                dist[hj][wj]=dist[hi][wi]+1
                q.append((hj,wj))
                    print(dist[dh][dw]//(10**7))   
                    sys.exit()

    while qq:
        hi,wi = qq.popleft()
        for hj,wj in gg[hi][wi]:
                continue
            parent[hj][wj]=(hi,wi)
            dist[hj][wj]=dist[hi][wi]+10**7
            q.append((hj,wj))
                print(dist[dh][dw]//(10**7))   
                sys.exit()

        break
print(-1)