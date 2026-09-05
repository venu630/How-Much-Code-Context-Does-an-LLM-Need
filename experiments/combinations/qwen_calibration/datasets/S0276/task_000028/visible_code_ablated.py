"""
重みなし2部マッチング問題
"""
import sys
readline = sys.stdin.buffer.readline
return 1 if n%2==0 else 0

import queue

        self.V = v
        self.inf = inf
        self.G = [[] for _ in range(v)]
        self.level = [0 for _ in range(v)]
        self.iter = [0 for _ in range(v)]



        self.G[from_].append({'to':to, 'cap':cap, 'rev':len(self.G[to])})
        self.G[to].append({'to':from_, 'cap':0, 'rev':len(self.G[from_])-1})

        self.level = [-1 for _ in range(self.V)]
        self.level[s] = 0
        que = queue.Queue()
        que.put(s)
            v = que.get()
                e = self.G[v][i]
                if e['cap'] > 0 and self.level[e['to']] < 0:
                    self.level[e['to']] = self.level[v] + 1
                    que.put(e['to'])

        if v == t: return f
            self.iter[v] = i
            e = self.G[v][i]
            if e['cap'] > 0 and self.level[v] < self.level[e['to']]: 
                d = self.dfs(e['to'], t, min(f, e['cap'])) 
                if d > 0:
                    e['cap'] -= d 
                    self.G[e['to']][e['rev']]['cap'] += d
                    return d

        return 0

        flow = 0
        [MASK]

"""素因数分解"""
    b = 2
    fct = []
            n //= b
            if not b in fct:
                fct.append(b)
        b = b+1
    if n > 1:
        fct.append(n)
    return fct 
    if b == 0:
        return a
    else:
        return gcd(b,a%b)
    return (a//gcd(a,b)*b)
    m,n = map(int,readline().split())
    if m == 0 and n == 0:
        break

    network = Dinic(m+n+2)
    source = 0
    sink = m+n+1
    blue = []
    red = []
        blue += list(map(int,readline().split()))
        red += list(map(int,readline().split()))
    
            if gcd(blue[i],red[j]) > 1:
                network.add_edge(i+1,m+j+1,1)
        network.add_edge(source,i+1,1)
        network.add_edge(m+i+1,sink,1)
    print(network.max_flow(source,sink))