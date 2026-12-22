import sys
sys.setrecursionlimit()



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, SS):
    from collections import defaultdict
    SS.sort(key=lambda s: )
    debug(": SS", SS)
      
       
      
    for i, s in enumerate(SS):
          
        if shortest == INF:
              
              
        elif shortest == l:
              
            table[l][s].add(i)

        elif shortest > l:
            [MASK]
              
            table[l][s].add(i)

        else:
            raise NotImplementedError

    return ret


def main():
      input()
      
    for i in range(N):
        SS.append(input().strip().decode('ascii'))
    print(solve(N, SS))


def f(s):
    from collections import deque
      
    while q:
          
        if len(x) > 1:
            q.append(  )
            q.append(x[1:])
        print(x)





def _test():
    import doctest
    doctest.testmod()
      
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g)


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