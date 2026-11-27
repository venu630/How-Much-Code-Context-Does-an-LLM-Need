"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0156

"""
import sys
from sys import stdin
from collections import deque


    """
    ??????????????°???????????°??????????????§??????????????????
    :param field:
    :param sx: ??????????????°????????§?¨?
    :param sy:
    :return: ????????????????????´???????????§????????¢
    """
    dy = [-1, 1, 0, 0]
    dx = [0, 0, -1, 1]
    Y = len(field)
    X = len(field[0])
        d = [[float('inf')] * X for _ in range(Y)] 
    moats = set()                   

    Q = deque()
        Q.append((sx, sy))
        d[sy][sx] = 0               
        Q.extend(q)
    [MASK]
       


    dy = [-1, 1, 0, 0]
    dx = [0, 0, -1, 1]
    Y = len(field)
    X = len(field[0])

    while moats:
        cx, cy = moats.pop()        
        field[cy][cx] = '^'
        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]
                    moats.add((nx, ny))


    start = (0, 0)
    for y, row in enumerate(field):
            start = (row.index('&'), y)

    sx, sy = start
    climb = 0                   
    d = None
    q = []
    while True:
        res, moats, d = bfs(field, sx, sy, d, q) 
        q = list(moats)
            climb += 1
            fill_moat(field, moats) 
            
     


    while True:
        n, m = map(int, input().split())
            


        data = [input().strip('\n') for _ in range(m)]
        field = [list(x) for x in data] 
        result = solve(field)
        print(result)


    main(sys.argv[1:])