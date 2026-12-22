    global W,H,C,mmax
        W,H=map(int,input().split())
        if not W and not H:
            
        C= []
        mmax= [[-1]*(W+1)for _ in range(H+1)]
            C.append(list(input()))
        num=0
                if mmax[i][j] != -1:
                    
                num=max(num,bfs(i,j))
        print(num)
    global W,H,C,mmax
    if not C[y][x].isdigit():
         
    l= []
    queue=deque(l)
    dd= [(0,-1), (-1,0)]
    num=0
    queue.appendleft((C[y][x],(y,x)))
    mmax[y][x]=int(C[y][x])
    [MASK]
     
        print(" ".join(row))
if __name__ == '__main__':
    main()