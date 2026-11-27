from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
import itertools
from itertools import permutations,combinations
import sys
import bisect
import string
import math
import time
import random
    return int(input())
    return map(int,input().split())
    return [int(i) for i in input().split()]
    return [int(i)-1 for i in input().split()]
    return [ord(i)-97 for i in input()]
    return chr(nn+97)
    org_inp=[]
    g=[[] for i in range(n)]
        inp=LI()
        org_inp.append(inp)
            inp[0]-=1
            inp[1]-=1
        [MASK]
    return g,org_inp
        print(*inp,end=end)
 sys.stdin.readline()

    import random
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax) for _ in range(n)]
    return n,a









    p=deque()
    p.append(x)
    v[x]=0
        c=p.popleft()
                p.append(i)
                v[i]=v[c]+1
    return



    ans=0
    p=deque()
    p.append(x)
    w[x]=0
        c=p.popleft()
                p.append(i)
                    ans=max(ans,v[i])
                    
                    w[i]=-inf
                    w[i]=w[c]+1
                        ans=max(ans,v[i])
                    ans=max(ans,v[i]-1)
                
    return ans


bfs(a)

print(ans)