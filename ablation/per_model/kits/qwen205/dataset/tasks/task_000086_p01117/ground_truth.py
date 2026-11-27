while True:
    N, M = [int(x) for x in input().split()]
    if N==0 and M==0:
        break
    P = []
    for i in range(M):
        P.append([int(x) for x in input().split()])

    A = []
    for i in range(N):
        temp = 0
        for j in range(M):
            temp += P[j][i]    
        A.append(temp)

    print(max(A))
