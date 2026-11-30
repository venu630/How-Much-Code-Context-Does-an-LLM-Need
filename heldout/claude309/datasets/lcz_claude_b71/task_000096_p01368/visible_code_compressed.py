# ... 



def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]

# ... 










    def search(self):
        n = self.N
        nl = list(range(n))
        d = [[inf] * n for _ in nl]
        for i in range(n):
            d[i][i] = 0
        for k,v in self.E.items():
            dk = d[k]
            for b,c in v:
                # consider multiple edges
                if dk[b] > c:
                    dk[b] = c
        for i in nl:
            di = d[i]
            for j in nl:
                if i == j:
                    continue
                dj = d[j]
                for k in nl:
                    if i != k and j != k and dj[k] > dj[i] + di[k]:
                        dj[k] = dj[i] + di[k]
        return d

# ... 






def main():
    rr = []


 
    def f(n,m,l):
        ma = [LI() for _ in range(m)]
        la = [LI() for _ in range(l)]
        e = collections.defaultdict(list)
        for u,v,d in ma:
            e[u].append((v,d))
            e[v].append((u,d))
        wf = WarshallFloyd(e,n)
        wd = wf.search()
        e2 = collections.defaultdict(set)
        [MASK]

        # for k,v in e2.items():
        #     print('k,v',k,v)
        fl = Flow(e2,l*2+2)
        t = fl.max_flow(l*2,l*2+1)
        # print('t',t)
        return l - t
 

    # ... 

    return '\n'.join(map(str,rr))
 

    # ... 