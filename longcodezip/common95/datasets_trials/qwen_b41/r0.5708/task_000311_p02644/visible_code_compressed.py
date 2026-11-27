# ... 





    def make_divisors(n):

    # ... 

        return divisors
    N = I()

    A = LI()
    C = set()
    n = 10**6+1
    D = [False]*n
    ans = 0
    for a in A:
        if a in D:
            D[a] = False
            continue
        D[a] = True
        C.add(a)
 

    # ... 



def examE():
    N, Q = LI()
    AB = [LI()for _ in range(N)]



    ans = 0
    print(ans)
    return



def examF():
    H, W, K = LI()
    x1,y1,x2,y2 = LI()
    x1 -= 1; y1 -= 1; x2 -= 1; y2 -= 1
    C = [SI()for _ in range(H)]



    def bfs_grid(h, w, s, maze):
        distance = [[inf] * w for _ in range(h)]


 
        def bfsg():

            queue = deque()
            queue.append(s)
            distance[s[0]][s[1]] = 0
            [MASK]
 

            return distance
 
        return bfsg()
    L = bfs_grid(H,W,(x1,y1),C)

    #print(L)
    ans = L[x2][y2]
    if ans==inf:
        ans = -1
    print(ans)
    return
 

        # ... 



def LI(): return list(map(int,sys.stdin.readline().split()))

# ... 



def LSI(): return list(map(str,sys.stdin.readline().split()))

# ... 


def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep

# ... 

sys.setrecursionlimit(10**7)
 

# ... 

"""