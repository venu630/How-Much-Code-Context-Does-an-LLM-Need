sys.setrecursionlimit(10**6)

    print(*x, file=sys.stderr)
    SS.sort(key=lambda s:-len(s))
    debug(": SS",SS)
    ret=0
    table=defaultdict(lambda:defaultdict(set))
    shortest=INF
        l=len(s)
        if shortest == INF:
            shortest=l
            table[l][s]=set([i])
        elif shortest == l:
            ret+=len(table[l][s])
            table[l][s].add(i)
        elif shortest > l:
            [MASK]
            ret+=len(table[l][s])
            table[l][s].add(i)
        else:
             
     
    N=int(input())
    SS= []
        SS.append(input().strip().decode('ascii'))
    print(solve(N, SS))
    q=deque([s])
        x=q.popleft()
        if len(x) > 1:
            q.append(x[0]+x[2:])
            q.append(x[1:])
        print(x)
    doctest.testmod()
    g=globals()
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k],g)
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