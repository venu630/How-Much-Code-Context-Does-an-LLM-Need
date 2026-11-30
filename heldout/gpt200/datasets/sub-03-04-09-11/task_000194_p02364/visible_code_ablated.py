import sys
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
from math import floor,ceil,sqrt,factorial,log 
from heapq import heappop, heappush, heappushpop, heapify
from collections import Counter,defaultdict,deque
from itertools import accumulate,permutations,combinations,product,combinations_with_replacement
from bisect import bisect_left,bisect_right
from copy import deepcopy
inf=float('inf')
mod = 10**9+7
    for a in A:     print(*a,sep='\n')
return int(n)-1
return map(int,input().split())
return map(float,input().split())
return map(INT_,input().split())
return list(MI())
return [int(x)-1for x in input().split()]
return list(MF())
return [I()for _ in range(n)]
return [LI()for _ in range(n)]
return [LI_()for _ in range(n)]
return [list(map(int,l.split()))for l in input()]
return int(input())
return float(input())
return input().replace('\n','')
        self.nodes=[-1]*n

            return x
            self.nodes[x]=self.get_root(self.nodes[x])
            return self.nodes[x]

        root_x=self.get_root(x)
        root_y=self.get_root(y)
        [MASK]

    N,M=MI()
    uf=UnionFind(N)
    get_root,unite,nodes=uf.get_root,uf.unite,uf.nodes

    edge= []
    for i in range(M):
        s,t,c=MI()
        edge.append((c,s,t))


    edge.sort()

    ans=0
    for cost,u,v in edge:
            unite(u,v)
            ans+=cost

    print(ans)
    main()
"""
 N,M = MI()
    edge = [[] for _ in range(N)]
    for i in range(M):
        s,t,c = MI()
        edge[s].append((c,t))
        edge[t].append((c,s))
    pri_queue = edge[0]
    heapify(pri_queue)
    spanning = set([0])
    ans = 0
    # print(pri_queue)
    while pri_queue:
        cost,to = heappop(pri_queue)
        if to not in spanning:
            # print(to)
            ans += cost
            spanning.add(to)
            for cost,to in edge[to]:
                heappush(pri_queue,(cost,to))
    print(ans)
"""