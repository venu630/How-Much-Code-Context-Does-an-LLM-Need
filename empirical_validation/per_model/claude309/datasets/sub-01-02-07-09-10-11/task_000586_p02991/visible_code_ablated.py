sys.setrecursionlimit(1<<25)
def mina(*argv, sub=1):   
def read_a_int():  read()
def read_ints():  read()
def read_col(H):
    '''H is number of rows
    A列、B列が与えられるようなとき
    ex1)A,B=read_col(H)    ex2) A,=read_col(H) #一列の場合'''
    ret= []
    for _ in range(H):
        ret.append(list(map(int,read().split())))
     
def read_tuple(H):
    '''H is number of rows'''
    ret= []
    for _ in range(H):
        ret.append(tuple(map(int,read().split())))
     
def read_matrix(H):
    '''H is number of rows'''
    ret= []
    for _ in range(H):
        ret.append(list(map(int,read().split())))
     
class PriorityQueue:
    def __init__(self, heap):
        '''
        heap ... list
        '''
        self.heap=heap
        heapify(self.heap)
    def push(self, item):
        heappush(self.heap,item)
    def pop(self):
         
    def pushpop(self, item):
         
    def __call__(self):
         
    def __len__(self):
         
def dijkstra(graph, s, N):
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
     
def next_node(v):
    ret=set()
    q=deque([(0,v)])
    while q:
        d,u=q.popleft()
        if d == 3:
            ret.add(u)
            
        for to in graph[u]:
            q.append((d+1,to))
     


for _ in range(M):
    u,v=mina(*read_ints())
    graph[u].append(v)
print(D[T] if D[T] != INF else -1)