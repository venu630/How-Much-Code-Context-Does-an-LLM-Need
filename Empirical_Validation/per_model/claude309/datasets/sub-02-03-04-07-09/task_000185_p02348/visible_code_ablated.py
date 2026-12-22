
import sys

sys.setrecursionlimit(10**6)




    global debug_indent
    x = list(x)
    indent = 0
        indent = 1
        debug_indent -= 1
    x[0] = "  " * debug_indent + x[0]
    print(*x, file=sys.stderr)
    debug_indent += indent


    global N, SEGTREE_SIZE, NONLEAF_SIZE
    N = depth
    SEGTREE_SIZE = 1 << N
    NONLEAF_SIZE = 1 << (N - 1)


    left += SEGTREE_SIZE // 2
    right += SEGTREE_SIZE // 2
    while left < right:
            table[left] = action(table[left])
            left += 1
            right -= 1
            table[right] = action(table[right])
        left //= 2
        right //= 2


    pos += NONLEAF_SIZE
    down_propagate(table, pos, binop, unity)
     


    for max_level in range(N):
            max_level -= 1
            
    for level in range(max_level):
        i = pos >> (max_level - level)

        table[i * 2] = binop(table[i], table[i * 2])
        table[i * 2 + 1] = binop(table[i], table[i * 2 + 1])
        table[i] = unity


    for i, x in enumerate(xs, NONLEAF_SIZE):
        table[i] = x


    strs = [str(x) for x in xs]
        for i in range(NONLEAF_SIZE, SEGTREE_SIZE):
            strs[i] = strs[i][:maxsize]
    s = max(len(s) for s in strs[NONLEAF_SIZE:])
        minsize = s

    result = ["|"] * N
    level = 0
    next_level = 2
    for i in range(1, SEGTREE_SIZE):
            level += 1
            next_level *= 2
        width = ((minsize + 1) << (N - 1 - level)) - 1
        result[level] += strs[i].center(width) + "|"
    print(*result, sep="\n")


    from operator import add
    N, Q = map(int, input().split())
    depth = N.bit_length() + 1
    set_depth(depth)
    action_unity = (-1, INF)
    table = [action_unity] * SEGTREE_SIZE

    for time in range(Q):
        q, *args = map(int, input().split())
            s, t, new_value = args
            range_update(table, s, t + 1, lambda x: (time, new_value))

            print(down_propagate_to_leaf(
                table, args[0], max, action_unity)[1])




    """
    >>> as_input(T1)
    >>> main()
    1
    3
    """


    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
    f = io.StringIO(s.strip())

         f.readline() 

         f.read() 


    print("compiling")
    from numba.pycc import CC
    cc = CC('my_module')
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    input = sys.stdin.buffer.readline
    read = sys.stdin.buffer.read

    [MASK]

    main()