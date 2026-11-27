import sys
from collections import deque


    global W,H,C,mmax

    while True:
        W,H = map(int,input().split())
            
        C = []
        mmax = [[-1]*(W+1) for _ in range(H+1)]
        for _ in range(H):
            C.append(list(input()))

        num = 0


        for i in reversed(range(H)):
            for j in reversed(range(W)):
                    
                num = max(num, bfs(i,j))
        
        print(num)


    global W,H,C,mmax

         

    l = []
    queue = deque(l)
    dd = [(0,-1), (-1,0)]
    num = 0

    queue.appendleft((C[y][x],(y,x)))
    mmax[y][x] = int(C[y][x])

    [MASK]

     









    for row in mmap:
        print(" ".join(row))

            

    main()