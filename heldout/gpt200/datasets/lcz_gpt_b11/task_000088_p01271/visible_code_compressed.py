import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 998244353
dd = [(0,-1),(1,0),(0,1),(-1,0)]
ddn = [(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,-1),(-1,0),(-1,1)]



def LI(): return [int(x) for x in sys.stdin.readline().split()]


def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]

# ... 







 

def main():

    # ... 

    while True:
        w,h = LI()

        if w == 0:
            break
        print(w,h)
        la = ["#" * (w+2)]
        ra = ["#" * (w+2)]
        for _ in range(h):
            l,r = LS()
            la.append("#{}#".format(l))
            ra.append("#{}#".format(r))
        la.append("#" * (w+2))
        ra.append("#" * (w+2))
        ls = None

        rs = None
        lp = None
        rp = None
        [MASK]

    # ... 


 

        def search(s):

            q = []
            q.append(s)
            v = set()
            v.add(s)
            qi = 0
            while len(q) > qi:
                u = q[qi]
                qi += 1
 

        # ... 

                    uv = ((li,lj), (ri,rj))
                    if uv in v:
                        continue
                    v.add(uv)
                    if (li,lj) == lp and (ri,rj) == rp:
                        # print(len(q))
                        return True
                    if (li,lj) == lp:
                        continue
                    if (ri,rj) == rp:
                        continue
 

                    q.append(uv)
 

            # print(len(q))
            return False
 

        if search((ls,rs)):
            rr.append('Yes')
        else:
            rr.append('No')
        # print(rr[-1])
 


    return '\n'.join(map(str,rr))
 


print(main())