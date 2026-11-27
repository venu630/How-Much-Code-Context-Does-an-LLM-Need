
import sys
from collections import deque

return sys.stdin.readline().strip()

[MASK]
        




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