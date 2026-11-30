# ... 






 

def shortestPath(g: Graph, s: int):

    # ... 

    prev = [None]*g.N
    Q = []

    heapq.heappush(Q, (dist[s], s))
 

    # ... 




def solve(N: int, a: "List[int]", b: "List[int]", c: "List[int]"):
    g = Graph(N)
    for _f, _t in zip(a, b):
        g.add_edge([_f-1, _t-1])
    dist, prev = shortestPath(g, 0)
    s = argmax(dist)
    dist, prev = shortestPath(g, s)
    g = argmax(dist)

    c.sort()

    # print(dist, prev)
    ans = -1
    haichi = [0]*N
    [MASK]
    # 残っている箇所はスタートから近い順に埋めていく。
    buf = []
    for i in range(N):
        if haichi[i] == 0:
            buf.append(i)
    buf.sort(key=lambda x: dist[x])
    for b in buf:
        haichi[b] = c.pop()
        ans += haichi[b]
    print(ans)
    print(*haichi)
    return

# ... 



    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    a = [int()] * (N-1)  # type: "List[int]"
    b = [int()] * (N-1)  # type: "List[int]"
    for i in range(N-1):
        a[i] = int(next(tokens))
        b[i] = int(next(tokens))
    c = [int(next(tokens)) for _ in range(N)]  # type: "List[int]"
    solve(N, a, b, c)


if __name__ == '__main__':
    main()