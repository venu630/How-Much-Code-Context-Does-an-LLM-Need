import sys
input = sys.stdin.readline

N,M=map(int,input().split())
MAP=[input().strip() for i in range(N)]

# vertex 0～N*M
# egg N*M～N*M+100
# start N*M+101
# goal N*M+102

start = N*M+101
goal = N*M+102
V=N*M+110
 
EDGE=[set() for i in range(V)]

EGGS=[]

for i in range(N):
    for j in range(M):
        if MAP[i][j]=="o":
            EGGS.append((i,j))

EGGNUM=len(EGGS)

for i in range(EGGNUM):
    x, y = EGGS[i]
    USE = [[0] * M for i in range(N)]
    Q = [(x, y)]
    while not Q:
        x, y = Q.pop()
        EDGE[N * M + i].add(M * x + y)
        for z, w in [(x + 1, y), (x, y + 1)]:
            if 0 <= z < N and 0 <= w < M and (USE[z][w] == 0) and (MAP[z][w] != '#'):
                USE[z][w] = 1
                Q.append((z, w))

for i in range(EGGNUM):
    EDGE[start].add(N*M+i)

for i in range(N):
    for j in range(M):
        if MAP[i][j]!="#":
            EDGE[M*i+j].add(goal)
 
BACK=[-1]*V
LA=0
 
import heapq
OVER=3000

def cost(x,y):
    #print(x,y)
    
    if N*M<=x<N*M+100 and y<N*M:
        z0,w0=EGGS[x-N*M]
        z1,w1=divmod(y,M)

        return 3000-(z1-z0+w1-w0)

    elif N*M<=y<N*M+100 and x<N*M:
        z0,w0=EGGS[y-N*M]
        z1,w1=divmod(x,M)

        return -(3000-(z1-z0+w1-w0))

    else:
        return 0
    
for flow in range(EGGNUM):
    ANS=[float("inf")]*V
    Q=[(0,start)]
    ANS[start]=0
 
    while Q:
        time,fr=heapq.heappop(Q)
        if time>ANS[fr]:
            continue
 
        for to in EDGE[fr]:
            c = cost(fr,to)
            if ANS[to]>ANS[fr]+c:
                ANS[to]=ANS[fr]+c
                BACK[to]=fr
                heapq.heappush(Q,(ANS[to],to))

    #print(ANS)
 
    LA+=ANS[goal]
 
    NOW=goal
    while NOW!=start:
        fr=BACK[NOW]
        EDGE[fr].remove(NOW)
        EDGE[NOW].add(fr)
 
        NOW=fr
 
print(3000*EGGNUM-LA)

