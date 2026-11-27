sys.setrecursionlimit(10**6)

def debug(*x):
    
def solve(N, K, SS):
    count= [0]* (N+10)
    count[0]=1
    accum= [0]* (N+10)
    accum[0]=1
    [MASK]
    ret=count[N-1]
     
def main():
    N,K=map(int,.split())
    SS= []
    for i in range(K):
        SS.append(tuple(map(int,.split())))
    
def _test():
    doctest.testmod()
    g=globals()
    for k in sorted(g):
            doctest.run_docstring_examples(g[k],g,name=k)
def as_input(s):
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(,"ascii")
    g["read"]=lambda:bytes(,"ascii")
    
    _test()
    sys.exit()
main()