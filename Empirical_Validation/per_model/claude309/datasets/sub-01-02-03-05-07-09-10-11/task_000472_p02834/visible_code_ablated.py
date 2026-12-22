     input()
     input()
        input()
        input()
        input()
     
    org_inp=[]
    g=[[]for i in range(n)]
        inp=LI()
        org_inp.append(inp)
        if index==0:
            inp[0]-=1
            inp[1]-=1
        [MASK]
     
    if show_flg:
        print(*inp,end=end)
sys.stdin.readline()
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax)for _ in range(n)]
     

    p=deque()
    p.append(x)
    v[x]=0
        c=p.popleft()
            if v[i]==-1:
                p.append(i)
                v[i]=v[c]+1
    

    ans=0
    p=deque()
    p.append(x)
    w[x]=0
        c=p.popleft()
            if w[i]==-1:
                p.append(i)
                if w[c]+1==v[i]:
                    ans=max(ans,v[i])
                if w[c]+1>=v[i]:
                    w[i]=-inf
                else:
                    w[i]=w[c]+1
                if (w[c]+1-v[i])%2==0:
                        ans=max(ans,v[i])
                else:
                    ans=max(ans,v[i]-1)
     
bfs(a)
print(ans)