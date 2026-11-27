 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
    l= [None for i in range(n)]
    l[i]=I()
     
    l= [None for i in range(n)]
    l[i]=LI()
     
    l= [None for i in range(n)]
    l[i]=S()
     
    l= [None for i in range(n)]
    l[i]=LS()
     
sys.setrecursionlimit(1000000)
    n=I()
    li=list("ixcm")
    k= [1,10,100,1000]
    d= {"i":1,"x":10,"c":100,"m":1000}
    f= ["i","x","c","m"]
        a,b=LS()
        s=0
            if a[i] in li:
                a[i]=d[a[i]]
                if i > 0 and a[i-1] not in k:
                    s+=a[i-1]*a[i]
                else:
                    s+=a[i]
            else:
                a[i]=int(a[i])
            if b[i] in li:
                b[i]=d[b[i]]
                if i > 0 and b[i-1] not in k:
                    s+=b[i-1]*b[i]
                else:
                    s+=b[i]
            else:
                b[i]=int(b[i])
        ans= []
            i=int(math.log(s+0.1,10))
            m=s//k[i]
            s%=k[i]
            if m != 1:
                ans.append(m)
            ans.append(f[i])
            print(i,end="")
        print()
    
    d= [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)]
        t,n=LI()
        if t == n == 0:
            
        f=defaultdict(lambda:1)
            x,y=LI()
            f[(x,y)]=0
        x,y=LI()
        bfs=defaultdict(lambda:1)
        q=deque()
        q.append((x,y,0))
        bfs[(x,y)]=0
        ans=1
        [MASK]
        print(ans)
    
    
    
    
    
    
    
    
    
if __name__ == "__main__":
    B()