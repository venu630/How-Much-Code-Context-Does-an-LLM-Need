import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
n,*t=map(int,open(0).read().split())
return int(input())
return input()
return input().split()
return [i for i in input().split()]
return map(int,input().split())
return [int(i) for i in input().split()]
return [int(i)-1 for i in input().split()]
return [int(input()) for i in range(n)]
return [int(input())-1 for i in range(n)]
return [ord(i)-97 for i in input()]
return chr(n+97)
return ''.join([chr(i+97) for i in ls])
return map(int,open(0).read().split())
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
    return g,org_inp
    mp=[boundary]*(w+2);found={}
        s=input()
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[boundary]+[mp_def[j] for j in s]+[boundary]
    mp+=[boundary]*(w+2)
    return h+2,w+2,mp,found
return GI(n,n-1)
    rt=[0]
    rt+=[rt[-1]+i]
    return rt
    rt=[]
    s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
    return rt
    return x
    return y
    x,y=y,x%y
    return y
print(['NO','YES'][x])
print(['No','Yes'][x])
    print(*inp,end=end)

 sys.stdin.readline()

    n=len(edge)
    d=[(0 if st==i else inf) for i in range(n)]
    prev=[0]*n
    q=[(j,i) for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
        dist,cur=heappop(q)
            continue
        v[cur]=True
            alt=d[cur]+dist
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
    return d,prev




    d,_=dijkstra(e_gas,i)
            g[i]+=(j,1),
            g[j]+=(i,1),


    d,_=dijkstra(g,i)
    dist+=[d]

    s,t=LI_()
    ans=dist[s][t]-1
        ans=-1
    print(ans)