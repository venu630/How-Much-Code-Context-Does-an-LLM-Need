# ... 



def examD():
    ans = 0
    print(ans)
    return

# 解説AC


def examE():

    N = I()
    Bnum = [-1]*N
    Wnum = [-1]*N
    B = {}
    W = {}
    for i in range(2*N):
        c, a = LSI()

        a = int(a)-1
        if c=="W":
            W[i] = a+1
            Wnum[a] = i
        else:
            B[i] = a+1
            Bnum[a] = i
    SB = [[0]*(N*2) for _ in range(N+1)]; SW = [[0]*(N*2) for _ in range(N+1)]
    [MASK]

    for i in range(2*N):
        if not i in W:
            continue
        cur = W[i]
        cnt = 0
        SW[cur][i] = 0
        for j in range(2*N):
            if not j in W:
                SW[cur][j] = cnt
                continue
            if W[j]<=cur:
                cnt += 1
            SW[cur][j] = cnt
    #for b in SB:

        #print(b)
    #print(SW)
    #print(SW,len(SW))
 

    # ... 




def LI(): return list(map(int,sys.stdin.readline().split()))

# ... 



def LSI(): return list(map(str,sys.stdin.readline().split()))

# ... 
