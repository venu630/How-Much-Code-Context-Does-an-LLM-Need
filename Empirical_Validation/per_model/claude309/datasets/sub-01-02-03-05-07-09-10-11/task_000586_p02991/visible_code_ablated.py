sys.setrecursionlimit(1<<25)
  
 read()
 read()
    '''H is number of rows
    A列、B列が与えられるようなとき
    ex1)A,B=read_col(H)    ex2) A,=read_col(H) #一列の場合'''
    ret= []
        ret.append(list(map(int,read().split())))
     
    '''H is number of rows'''
    ret= []
        ret.append(tuple(map(int,read().split())))
     
    '''H is number of rows'''
    ret= []
        ret.append(list(map(int,read().split())))
     
        '''
        heap ... list
        '''
        self.heap=heap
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
    pq=deque([])
    D= [2**31]*N
    D[s]=0
    pq.append((D[s],s))
    [MASK]
     
    ret=set()
    q=deque([(0,v)])
        d,u=q.popleft()
        if d == 3:
            ret.add(u)
            
            q.append((d+1,to))
     


    u,v=mina(*read_ints())
    graph[u].append(v)
print(D[T] if D[T] != INF else -1)