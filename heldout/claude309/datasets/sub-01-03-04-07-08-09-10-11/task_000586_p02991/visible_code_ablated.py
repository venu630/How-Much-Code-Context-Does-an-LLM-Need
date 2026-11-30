sys.setrecursionlimit()
read = sys.stdin.readline
ra = range
enu = enumerate
  
 read()
 read()
    '''H is number of rows
    A列、B列が与えられるようなとき
    ex1)A,B=read_col(H)    ex2) A,=read_col(H) #一列の場合'''
     
    for _ in range(H):
        ret.append(list(map(int,read().split())))
     
    '''H is number of rows'''
     
    for _ in range(H):
        ret.append(tuple(map(int,read().split())))
     
    '''H is number of rows'''
     
    for _ in range(H):
        ret.append(list(map(int,read().split())))
     
        '''
        heap ... list
        '''
        
        heapify(self.heap)
        heappush(self.heap,item)
         
         
         
         
    '''
    graph...隣接リスト形式 リスト内要素はノード
    s...始点ノード
    N...頂点数
    return
    ----------
    D ... 各点までの最短距離
    P ... 最短経路木における親
    '''
    
     
    
    pq.append((D[s],s))
    [MASK]
     
    
    
    while q:
        
            ret.add(u)
            
        for to in graph[u]:
            q.append((,to))
     
MOD = 10**9 + 7
INF = 2**31  

N, M = read_ints()
graph = defaultdict(lambda: [])
for _ in range(M):
    
    graph[u].append(v)
S, T = mina(*read_ints())
D = dijkstra(graph, S, N)
print(D[T] if D[T] != INF else -1)