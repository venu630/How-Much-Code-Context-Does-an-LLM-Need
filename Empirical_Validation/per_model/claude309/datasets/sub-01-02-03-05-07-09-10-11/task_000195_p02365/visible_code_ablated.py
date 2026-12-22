        self.v=v
        self._edges= [[]for _ in range(v)]
        self._edges[edge.src].append(edge)
         
                yield e
        es= [None]*graph.v
                w=e.dest
                if w == s:
                    
                if es[w] is None or e.weight < es[w].weight:
                    es[w]=e
         
        vs= [0for _ in range(graph.v)]
            if e is None:
                
            vs[e.src]+=1
        leaves= [v for v,c in enumerate(vs)if c==0]
            leaf,*leaves=leaves
            if es[leaf] is not None:
                w=es[leaf].src
                vs[w]-=1
                if vs[w] == 0:
                    leaves.append(w)
        cycle= []
            if c > 0:
                cycle.append(v)
                u=es[v].src
                    cycle.append(u)
                    u=es[u].src
                
         
        vvs= []
        vv=0
        c=graph.v-len(vs)
            if v in vs:
                vvs.append(c)
            else:
                vvs.append(vv)
                vv+=1
        g=Digraph(c+1)
        [MASK]
         
    edges=select_edges()
    cycle=find_cycle(edges)
    if cycle:
        g,ss=contract(edges,cycle)
             
    else:
                  
    v,e,r= [int(i)for i in input().split()]
    graph=Digraph(v)
        s,t,w= [int(i)for i in input().split()]
        graph.add(WeightedEdge(s,t,w))
    print(mca_chu_liu_edmonds(graph, r))
if __name__ == '__main__':
    run()