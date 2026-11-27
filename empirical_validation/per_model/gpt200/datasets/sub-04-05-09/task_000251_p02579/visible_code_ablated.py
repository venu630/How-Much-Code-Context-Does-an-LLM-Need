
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


            g[i][j].append((i+1,j))        
            g[i][j].append((i-1,j))        
            g[i][j].append((i,j+1))        
            g[i][j].append((i,j-1))        


        wpg2[i][j]=1
        wpg2[i][j]=1
        wpg2[i][j]=1
        wpg2[i][j]=1
                






            wpg.append((i,j))
                
                gg[i][j].append((i+ii,j+jj))        

q=deque([(ch,cw)])
qq=deque()
parent=[[-1]*w for i in range(h)]
parent[ch][cw]=0
dist=[[-1]*w for i in range(h)]
dist[ch][cw]=0
        hi,wi = q.popleft()
            qq.append((hi,wi))
                continue
                parent[hj][wj]=(hi,wi)
                dist[hj][wj]=dist[hi][wi]+1
                q.append((hj,wj))
                    print(dist[dh][dw]//(10**7))   
                    sys.exit()

        hi,wi = qq.popleft()
                continue
            parent[hj][wj]=(hi,wi)
            dist[hj][wj]=dist[hi][wi]+10**7
            q.append((hj,wj))
                print(dist[dh][dw]//(10**7))   
                sys.exit()

        break
print(-1)