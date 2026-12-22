import sys
sys.setrecursionlimit()



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, K, SS):
          
      
          
      

    [MASK]

        
    return ret % MOD


def main():
        input()
      
    for i in range(K):
        SS.append(tuple(map(int, input().split())))
    print(solve(N, K, SS))








def _test():
    import doctest
    doctest.testmod()
      
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g, name=k)


def as_input(s):
    "use in test, use given string as input file"
    import io
      
      
       f.readline() 
       f.read() 



if sys.argv[-1] == "-t":
    print("testing")
    _test()
    sys.exit()

main()