sys.setrecursionlimit(10**6)



def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, AS, BS):
    acount= [0]* (N+10)
    bcount= [0]* (N+10)
        acount[AS[i]]+=1
        bcount[BS[i]]+=1

    overlap= []
    queue= []
            print("No")
            
            overlap.append(i)
            heappush(queue, (-acount[i]-bcount[i],i))

    debug("queue",queue)
    ret= []
        cx,x=heappop(queue)
        [MASK]

    print("Yes")
    print(*ret, sep=" ")


def main():
    N=int(input())
    AS=list(map(int,input().split()))
    BS=list(map(int,input().split()))
    solve(N,AS,BS)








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