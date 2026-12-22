from heapq import heappush, heappop
import sys
sys.setrecursionlimit()



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, AS, BS):
          
          
    for i in range(N):
          
          

      
      
    for i in range(N + 10):
        if acount[i] + bcount[i] > N:
            print("No")
            return
        if acount[i] and bcount[i]:
            overlap.append(i)
        if bcount[i]:
            heappush(queue, (   , i))

    debug("queue", queue)
      
    for i in range(N):
           
        [MASK]

    print("Yes")
    print(*ret, sep=" ")


def main():
      input()
       input()
       input()
    solve(N, AS, BS)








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