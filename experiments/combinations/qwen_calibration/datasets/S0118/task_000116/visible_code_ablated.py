#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10**6)
# sys.maxsize # float("inf")

# Strongly connected component
# derived from https://atcoder.jp/contests/practice2/submissions/16645774


    """
    edges: [(v1, v2)]
    """
    from collections import defaultdict

    reverse_edges = defaultdict(list)
            reverse_edges[v2].append(v1)

    terminate_order = []
    done = [0] * num_vertex  # 0 -> 1 -> 2
    count = 0
        if done[i0]:
            
        queue = [~i0, i0]
        [MASK]

    done = [0] * num_vertex
    result = []
        if done[i0]:
            
        component = []
        queue = [~i0, i0]
            i = queue.pop()
            if i < 0:
                if done[~i] == 2:
                    
                done[~i] = 2
                component.append(~i)
                
            if i >= 0:
                if done[i]:
                    
                done[i] = 1
                if done[j]:
                    
                queue.append(~j)
                queue.append(j)
        result.append(component)
     


    


    scc = get_strongly_connected_components(edges, N)
    
        


    # parse input
    N, M = map(int, .split())
    from collections import defaultdict
    edges = defaultdict(list)
        a, b = map(int, .split())
        edges[a].append(b)
    solve(N, M, edges)


# tests


    import doctest
    doctest.testmod()
    g = globals()
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g, name=k)


    "use in test, use given string as input file"
    import io
    f = io.StringIO(s.strip())
    g = globals()
    g["input"] = lambda: bytes(, "ascii")
    g["read"] = lambda: bytes(, "ascii")



if sys.argv[-1] == "-t":
    
    _test()
    sys.exit()

main()