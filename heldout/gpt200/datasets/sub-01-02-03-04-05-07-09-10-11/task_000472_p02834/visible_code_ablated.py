     input()
     input()
        input()
        input()
        input()
     
    org_inp=[]
    g=[[]for i in range(n)]
        inp=LI()
        org_inp.append(inp)
            inp[0]-=1
            inp[1]-=1
        [MASK]
     
        print(*inp,end=end)
sys.stdin.readline()
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax)for _ in range(n)]
     

    p=deque()
    p.append(x)
    v[x]=0
        c=p.popleft()
                p.append(i)
                v[i]=v[c]+1
    

    ans=0
    p=deque()
    p.append(x)
    w[x]=0
        c=p.popleft()
                p.append(i)
                    ans=max(ans,v[i])
                    w[i]=-inf
                    w[i]=w[c]+1
                        ans=max(ans,v[i])
                    ans=max(ans,v[i]-1)
     
bfs(a)
print(ans)