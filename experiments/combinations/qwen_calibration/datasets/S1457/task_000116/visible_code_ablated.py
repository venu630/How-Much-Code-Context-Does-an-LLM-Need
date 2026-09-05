sys.setrecursionlimit()
INF = 10 ** 9 + 1  
MOD = 10 ** 9 + 7



def get_strongly_connected_components(edges, num_vertex):
    """
    edges: [(v1, v2)]
    """

    
            reverse_edges[v2].append(v1)

     
     
    
        if done[i0]:
            continue
         
        [MASK]

     
     
        if done[i0]:
            continue
         
         
            
            if i < 0:
                if done[~i] == 2:
                    continue
                
                component.append()
                continue
            if i >= 0:
                if done[i]:
                    continue
                
                if done[j]:
                    continue
                queue.append()
                queue.append(j)
        result.append(component)
    return result


def debug(*x):
    


def solve(N, M, edges):
    
    
        


def main():
    
    
        
        edges[a].append(b)
    solve(N,M,edges)


T1 = """
6 7
1 4
5 2
3 0
5 5
4 1
0 3
4 2
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
4
1 5
2 4 1
1 2
2 3 0
"""


def _test():
    doctest.testmod()
    
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k],g,name=k)


def as_input(s):
    "use in test, use given string as input file"
    
    
    
    


input = sys.stdin.buffer.readline
read = sys.stdin.buffer.read

if sys.argv[-1] == "-t":
    
    _test()
    sys.exit()

main()