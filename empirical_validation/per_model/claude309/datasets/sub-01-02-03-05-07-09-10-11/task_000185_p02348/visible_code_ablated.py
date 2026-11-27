sys.setrecursionlimit(10**6)

    global debug_indent
    x=list(x)
    indent=0
    if x[0].startswith("enter") or x[0][0] == ">":
        indent=1
    if x[0].startswith("leave") or x[0][0] == "<":
        debug_indent-=1
    x[0]="  "*debug_indent+x[0]
    print(*x, file=sys.stderr)
    debug_indent+=indent
    global N,SEGTREE_SIZE,NONLEAF_SIZE
    N=depth
    SEGTREE_SIZE=1<<N
    NONLEAF_SIZE=1<< (N-1)
    left+=SEGTREE_SIZE//2
    right+=SEGTREE_SIZE//2
        if left & 1:
            table[left]=action(table[left])
            left+=1
        if right & 1:
            right-=1
            table[right]=action(table[right])
        left//=2
        right//=2
    pos+=NONLEAF_SIZE
    down_propagate(table,pos,binop,unity)
     
        if 2 ** max_level > pos:
            max_level-=1
            
        i=pos>> (max_level-level)
        table[i*2]=binop(table[i],table[i*2])
        table[i*2+1]=binop(table[i],table[i*2+1])
        table[i]=unity
        table[i]=x
    strs= [str(x)for x in xs]
    if maxsize != None:
            strs[i]=strs[i][:maxsize]
    s=max(len(s)for s in strs[NONLEAF_SIZE:])
    if s > minsize:
        minsize=s
    result= ["|"]*N
    level=0
    next_level=2
        if i == next_level:
            level+=1
            next_level*=2
        width= ((minsize+1)<< (N-1-level))-1
        result[level]+=strs[i].center(width)+"|"
    print(*result, sep="\n")
    N,Q=map(int,input().split())
    depth=N.bit_length()+1
    set_depth(depth)
    action_unity= (-1,INF)
    table= [action_unity]*SEGTREE_SIZE
        q,*args=map(int,input().split())
        if q == 0:
            s,t,new_value=args
            range_update(table,s,t+1,lambda x: (time,new_value))
        else:
            print(down_propagate_to_leaf(
                table, args[0], max, action_unity)[1])
    """
    >>> as_input(T1)
    >>> main()
    1
    3
    """
    doctest.testmod()
    "use in test, use given string as input file"
    global read,input
    f=io.StringIO(s.strip())
         f.readline()
         f.read()
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    cc=CC('my_module')
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
    input=sys.stdin.buffer.readline
    read=sys.stdin.buffer.read
    [MASK]
    main()