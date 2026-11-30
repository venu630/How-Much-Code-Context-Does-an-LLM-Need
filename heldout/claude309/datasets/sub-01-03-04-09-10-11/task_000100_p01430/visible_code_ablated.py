sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+9
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
return [int(x)for x in sys.stdin.readline().split()]
return [int(x)-1for x in sys.stdin.readline().split()]
return [float(x)for x in sys.stdin.readline().split()]
return sys.stdin.readline().split()
return int(sys.stdin.readline())
return float(sys.stdin.readline())
return input()
return print(s, flush=True)
        self.EE=collections.defaultdict(set)
        for i in range(N):
            self.EE[i]|=e[i]
        self.E=e
        self.N=N
        self.nl=list(range(N))
        self.R=0
        e=self.E
        v=None
            v[c]=1
                return 1
            for i in e[c]:
                        e[c].remove(i)
                        e[i].add(c)
                    return 1
            return
        while True:
            v= [None]*self.N
                break
            self.R+=1
        return self.R
        self.E[u].add(v)
        self.E[v].add(u)
        self.EE[u].add(v)
        self.EE[v].add(u)
        return self.max_flow(s,t)
        e=self.E
        vv= [None]*self.N
            vv[c]=1
                return 1
            for i in e[c]:
                        e[c].remove(i)
                        e[i].add(c)
                    return 1
            return
            return
        uu=self.del_path_s(u,s)
        tt=self.del_path_s(t,v)
        self.R-=1
        e=self.E
        ee=self.EE
        v= [None]*self.N
                return
            v[c]=1
                return 1
            for i in e[c]:
                    continue
                    e[i].add(c)
                    return 1
            return
        return f(u)
        e=self.E
        ee=self.EE
        ee[u].remove(v)
        ee[v].remove(u)
        [MASK]
        return self.max_flow(s,t)
    rr= []
        ft= [LI()for _ in range(e)]
        mab= [LI()for _ in range(q)]
        e=collections.defaultdict(set)
        for fi,ti in ft:
            e[fi].add(ti)
            e[ti].add(fi)
        fl=Flow(e,n+1)
        r= []
        for m,a,b in mab:
                r.append(fl.max_flow_add(1,n,a,b))
                r.append(fl.max_flow_del(1,n,a,b))
        return r
    while 1:
        n,m,l=LI()
            break
        rr.extend(f(n,m,l))
        break
    return'\n'.join(map(str,rr))
print(main())