if os.getenv("LOCAL"):
    sys.stdin=open("_in.txt", "r")
sys.setrecursionlimit(10**9)
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        :param int size:
        :param collections.Iterable nodes:
        """
        assert size is not None or nodes is not None
        if size is not None:
            self._parents= [i for i in range(size)]
            self._ranks= [0for _ in range(size)]
            self._sizes= [1for _ in range(size)]
        else:
            self._parents= {k:k for k in nodes}
            self._ranks= {k:0for k in nodes}
            self._sizes= {k:1for k in nodes}
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        """
        x=self.root(x)
        y=self.root(y)
        if x == y:
            
        [MASK]
        """
        x が属する木の root
        :param x:
        """
        if self._parents[x] == x:
             
        self._parents[x]=self.root(self._parents[x])
         
        """
        x が属する木のノード数
        :param x:
        """
         
         
               
    
sys.stdin.buffer.readline()
sys.stdin.buffer.readline()   
 sys.stdin.buffer.readline()   
    v-=1
    u-=1
    graph[v].append(u)
    graph[u].append(v)
    seen[v]=True
    roots=set()
        if not seen[u]:
            
        roots.add(uf.root(u))
    use_all=uses[v]
        use_all+=uses[r]
    req_v=reqs[v]+use_all
        req_v=min(req_v,max(reqs[r],reqs[v])+use_all-uses[r])
        uf.unite(v,r)
    reqs[uf.root(v)]=req_v
    uses[uf.root(v)]=use_all
print(ans)