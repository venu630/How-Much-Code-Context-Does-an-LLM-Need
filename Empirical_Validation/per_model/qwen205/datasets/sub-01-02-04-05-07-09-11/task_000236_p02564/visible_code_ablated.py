sys.setrecursionlimit(10**6)




def get_strongly_connected_components(edges, num_vertex):
    """
    edges: [(v1, v2)]
    """

    reverse_edges=defaultdict(list)
            reverse_edges[v2].append(v1)

    terminate_order= []
    done= [0]*num_vertex
    count=0
            
        queue= [~i0,i0]
        [MASK]

    done= [0]*num_vertex
    result= []
            
        component= []
        queue= [~i0,i0]
            i=queue.pop()
                    
                done[~i]=2
                component.append(~i)
                
                    
                done[i]=1
                    
                queue.append(~j)
                queue.append(j)
        result.append(component)
     


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, M, edges):
    scc=get_strongly_connected_components(edges,N)
    print(len(scc))
        print(*[len(s)] + s)


def main():
    N,M=map(int,input().split())
    edges=defaultdict(list)
        a,b=map(int,input().split())
        edges[a].append(b)
    solve(N,M,edges)




def _test():
    doctest.testmod()
    g=globals()
            doctest.run_docstring_examples(g[k],g,name=k)


def as_input(s):
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(f.readline(),"ascii")
    g["read"]=lambda:bytes(f.read(),"ascii")



    print("testing")
    _test()
    sys.exit()

main()