sys.setrecursionlimit(10**6)

    print(*x, file=sys.stderr)
    acount= [0]* (N+10)
    bcount= [0]* (N+10)
        acount[AS[i]]+=1
        bcount[BS[i]]+=1
    overlap= []
    queue= []
        if acount[i] + bcount[i] > N:
            print("No")
            
        if acount[i] and bcount[i]:
            overlap.append(i)
        if bcount[i]:
            heappush(queue, (-acount[i]-bcount[i],i))
    debug("queue",queue)
    ret= []
        cx,x=heappop(queue)
        [MASK]
    print("Yes")
    print(*ret, sep=" ")
    N=int(input())
    AS=list(map(int,input().split()))
    BS=list(map(int,input().split()))
    solve(N,AS,BS)
    doctest.testmod()
    g=globals()
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k],g,name=k)
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(f.readline(),"ascii")
    g["read"]=lambda:bytes(f.read(),"ascii")
if sys.argv[-1] == "-t":
    print("testing")
    _test()
    sys.exit()
main()