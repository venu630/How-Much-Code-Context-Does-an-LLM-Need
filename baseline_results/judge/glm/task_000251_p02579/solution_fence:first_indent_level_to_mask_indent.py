
import sys
from collections import deque

def input(): return sys.stdin.readline().strip()

icase=0
import sys
from collections import deque

def input(): return sys.stdin.readline().strip()

H, W = map(int, input().split())
ch, cw = map(int, input().split())
dh, dw = map(int, input().split())
ch -= 1
cw -= 1
dh -= 1
dw -= 1

s = [input() for _ in range(H)]

# Directions for normal moves (up, down, left, right)
dxdy = [(1, 0), (-1, 0), (0, 1), (0, -1)]
# Directions for warp moves (5x5 area)
warp_dxdy = [(dx, dy) for dx in range(-2, 3) for dy in range(-2, 3) if dx != 0 or dy != 0]

# Initialize distance and visited arrays
INF = float('inf')
dist = [[INF] * W for _ in range(H)]
dist[ch][cw] = 0

# Use a deque for 0-1 BFS
q = deque()
q.append((ch, cw))

while q:
    x, y = q.popleft()

    # If reached the destination
    if x == dh and y == dw:
        print(dist[x][y])
        sys.exit()

    # Normal moves (cost 0)
    for dx, dy in dxdy:
        nx, ny = x + dx, y + dy
        if 0 <= nx < H and 0 <= ny < W and s[nx][ny] == '.':
            if dist[nx][ny] > dist[x][y]:
                dist[nx][ny] = dist[x][y]
                q.appendleft((nx, ny))

    # Warp moves (cost 1)
    for dx, dy in warp_dxdy:
        nx, ny = x + dx, y + dy
        if 0 <= nx < H and 0 <= ny < W and s[nx][ny] == '.':
            if dist[nx][ny] > dist[x][y] + 1:
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))

# If destination is unreachable
print(-1)
        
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
#wpg2=[[[] for i in range(w)] for i in range(h)]
wpg=[]


for j in ww:
    for i in hh[0:-1]:
#    if i+1<h:
        if s[i+1][j]==".":
            g[i][j].append((i+1,j))        
    for i in hh[1:]:
#    if 0<=i-1:
#    for j in ww:
        if s[i-1][j]==".":
            g[i][j].append((i-1,j))        
for i in hh:
    for j in ww[0:-1]:
#        if j+1<w:
        if s[i][j+1]==".":
            g[i][j].append((i,j+1))        
#for i in hh:
    for j in ww[1:]:
#        if 0<=j-1:
        if s[i][j-1]==".":
            g[i][j].append((i,j-1))        


#for i in hh:
#    for j in ww:
#        g[i][j]=[(i+ii,j+jj) for ii,jj in ij if (0<=(i+ii)<h and 0<=(j+jj)<w and s[i+ii][j+jj]==".")]
#        wpg2[i][j]=[(i+ii,j+jj) for ii,jj in ij if (0<=(i+ii)<h and 0<=(j+jj)<w and s[i+ii][j+jj]=="#")]
for i in hh:
    for j in ww:
        if i+1<h and s[i+1][j]=="#": wpg2[i][j]=1
        elif 0<=i-1 and s[i-1][j]=="#": wpg2[i][j]=1
        elif j+1<w and s[i][j+1]=="#": wpg2[i][j]=1
        elif 0<=j-1 and s[i][j-1]=="#": wpg2[i][j]=1
                
#        if (i+1<h and s[i+1][j]=="#") or \
#           (0<=i-1 and s[i-1][j]=="#") or \
#           (j+1<w and s[i][j+1]=="#") or \
#           (0<=j-1 and s[i][j-1]=="#"): 
#            wpg2[i][j]=1


#g=[[[(i+ii,j+jj) for ii,jj in ij if (0<=(i+ii)<h and 0<=(j+jj)<w and s[i+ii][j+jj]==".")] for j in ww ] for i in hh]


#wpg2=[[[(i+ii,j+jj) for ii,jj in ij if (0<=(i+ii)<h and 0<=(j+jj)<w and s[i+ii][j+jj]=="#")] for j in ww ] for i in hh]


for i in hh:
    for j in ww:
        if wpg2[i][j]>=1:
            wpg.append((i,j))
                
for i,j in wpg:
    for ii,jj in wpij:
         if 0<=i+ii and i+ii<h and 0<=j+jj \
            and j+jj<w and s[i+ii][j+jj]==".":
                gg[i][j].append((i+ii,j+jj))        

q=deque([(ch,cw)])
qq=deque()
parent=[[-1]*w for i in range(h)]
parent[ch][cw]=0
dist=[[-1]*w for i in range(h)]
dist[ch][cw]=0
while True:
    while q:
#        print("q1:",q)
        hi,wi = q.popleft()
        if len(gg[hi][wi])>0:
            qq.append((hi,wi))
        for hj,wj in g[hi][wi]:
            if parent[hj][wj] !=-1:
                continue
            else:
                parent[hj][wj]=(hi,wi)
                dist[hj][wj]=dist[hi][wi]+1
                q.append((hj,wj))
                if hj==dh and wj==dw:
                    print(dist[dh][dw]//(10**7))   
                    sys.exit()

    while qq:
        hi,wi = qq.popleft()
        for hj,wj in gg[hi][wi]:
            if parent[hj][wj]!=-1:
                continue
            parent[hj][wj]=(hi,wi)
            dist[hj][wj]=dist[hi][wi]+10**7
            q.append((hj,wj))
            if hj==dh and wj==dw:
                print(dist[dh][dw]//(10**7))   
                sys.exit()

    if len(q)==0:
        break
print(-1)   
