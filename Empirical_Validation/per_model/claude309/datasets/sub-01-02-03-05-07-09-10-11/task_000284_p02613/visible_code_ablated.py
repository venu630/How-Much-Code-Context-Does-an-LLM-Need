"""
    こんにちは。これはクシャルです
    Author : thekushalghosh (クシャル)
    Team   : CodeDiggers
    I prefer Python language over the C++ language :p :D
    Visit my website : thekushalghosh.github.io
"""
    n=inp()
    q,w,qq,ww=0,0,0,0
    [MASK]
    print("AC x",q)
    print("WA x",w)
    print("TLE x",qq)
    print("RE x",ww)
    global tt
    if not ONLINE_JUDGE:
        sys.stdin=open("input.txt","r")
        sys.stdout=open("output.txt","w")
    t=1
        solve()
    if not ONLINE_JUDGE:
        print("Time Elapsed :",time.time() - start_time,"seconds")
        sys.stdout.close()
    input()
    input()
    input()
    input()
    q= [0]*max(a)
        q[a[i]-1]=q[a[i]-1]+1
    
    q=dict()
        if a[i] not in q:
            q[a[i]]=0
        q[a[i]]=q[a[i]]+1
    
    q= [0]*26
        q[ord(a[i])-97]=q[ord(a[i])-97],1
    
    q= []
        if n % i == 0: q.append(i);q.append(n//i)
    
    q= []
    q.append(2);n=n//2
        q.append(i);n=n//i
    if n > 2: q.append(n)
    
    b= [[0]*len(a)for i in range(len(a))]
            b[i][j]=a[j][i]
    
if ONLINE_JUDGE:
    input=sys.stdin.readline
main()