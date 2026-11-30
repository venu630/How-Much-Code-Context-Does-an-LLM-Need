# ... 


















def main():
    rr = []



    def f(n,m,s,g):

# ... 



        def search(s):
            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            [MASK]

            return d

        d = search(g)
        if d[s] == inf:
            return 'NO'

        e = collections.defaultdict(list)
        ee = [['']*n for _ in range(n)]
        for x,y,lab in a:
            if d[x] == inf or d[y] == inf:
                continue
            e[x].append((y,lab))
            ee[x][y] = lab
        ml = 0
        for k,v in e.items():
            vl = max(map(lambda x: len(x[1]), v))
            ml += vl
        ml = ml * 2 + 2
        # print('a',a)
        # print('e',e)


 
        def search2(s, g):

        # ... 

            # print('d',d)
            return min([d[(g, _)] for _ in range(ml) if not d[(g, _)] is None])
 
        dg = search2(s, g)
        # print(infs,dg)
        if len(dg) >= ml // 2:
            return 'NO'
        return dg
 

        # ... 

        # print('rr', rr[-1])
 

    return '\n'.join(map(str,rr))
 

        # ... 