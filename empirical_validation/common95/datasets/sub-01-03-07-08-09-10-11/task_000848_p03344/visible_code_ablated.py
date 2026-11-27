if os.getenv("LOCAL"):
    open("_in.txt", "r")
sys.setrecursionlimit()
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        :param int size:
        :param collections.Iterable nodes:
        """
        assert         
        if size is not None:
                 
                
                
        else:
                 
                
                
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        """
        
        
        if x == y:
            
        [MASK]
        """
        x が属する木の root
        :param x:
        """
        if self._parents[x] == x:
             
        
         
        """
        x が属する木のノード数
        :param x:
        """
         
         
               
    
N,M=list(map(int,sys.stdin.buffer.readline().split()))
A,B=list(zip(*[map(int,sys.stdin.buffer.readline().split())for _ in range(N)]))
VU= [list(map(int,sys.stdin.buffer.readline().split()))for _ in range(M)]
graph = [[] for _ in range(M)]
for v, u in VU:
    
    
    graph[v].append(u)
    graph[u].append(v)
reqs = [max(0, a - b) for a, b in zip(A, B)]
uses = list(B)
idx = argsort(reqs)
uf = UnionFind(size=N)
seen = [False] * N
ans = [INF] * N
for v in idx:
    
    
    for u in graph[v]:
        if not seen[u]:
            
        roots.add(uf.root(u))
    
    for r in roots:
        
    
    for r in roots:
        
    for r in roots:
        uf.unite(v,r)
    
    
ans = reqs[uf.root(0)]
print(ans)