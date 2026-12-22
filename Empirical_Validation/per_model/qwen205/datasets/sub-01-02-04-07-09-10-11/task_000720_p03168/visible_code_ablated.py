sys.setrecursionlimit(10**6)

def debug(*x):
    print(*x)
def solve(N, probs):
    "void()"
    m= [0.0]* (N+1)
    m[0]=1.0
    for i in range(N):
        n= [0.0]* (N+1)
        for j in range(N):
            n[j+1]+=m[j]*probs[i]
        for j in range(N + 1):
            n[j]+=m[j]* (1-probs[i])
        m=n
     
def main():
    N=int(input())
    probs=list(map(float,input().split()))
    print(solve(N, probs))
def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    0.612
    """
def test_T3():
    """
    >>> as_input(T3)
    >>> main()
    0.3821815872
    """
def _test():
    doctest.testmod()
def as_input(s):
    "use in test, use given string as input file"
    global read,input
    f=io.StringIO(s.strip())
    input=f.readline
    read=f.read
    print("compiling")
    cc=CC('my_module')
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    input=sys.stdin.buffer.readline
    read=sys.stdin.buffer.read
    [MASK]
    main()