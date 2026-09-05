#!/usr/bin/env python3
import sys
sys.setrecursionlimit()
# sys.maxsize # float("inf")
# Strongly connected component
# derived from https://atcoder.jp/contests/practice2/submissions/16645774
def get_strongly_connected_components(edges, num_vertex):
    """
    edges: [(v1, v2)]
    """
    from collections import defaultdict
      
    for v1 in edges:
        for v2 in edges[v1]:
            reverse_edges[v2].append(v1)
      
          # 0 -> 1 -> 2
      
    for i0 in range(num_vertex):
        if done[i0]:
            continue
           
        [MASK]
        
      
    for i0 in terminate_order[::-1]:
        if done[i0]:
            continue
          
           
        while queue:
              
            if i < 0:
                if done[~i] == 2:
                    continue
                  
                component.append()
                continue
            if i >= 0:
                if done[i]:
                    continue
                  
            for j in reverse_edges[i]:
                if done[j]:
                    continue
                queue.append()
                queue.append(j)
        result.append(component)
    return result
def debug(*x):
    
def solve(N, M, edges):
       
    
    for s in scc:
        
def main():
    # parse input
        
    from collections import defaultdict
      
    for i in range(M):
            
        edges[a].append(b)
    solve(N, M, edges)
# tests
def _test():
    import doctest
    doctest.testmod()
      
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g, name=k)
def as_input(s):
    "use in test, use given string as input file"
    import io
      
      
        
        
if sys.argv[-1] == "-t":
    
    _test()
    sys.exit()
main()