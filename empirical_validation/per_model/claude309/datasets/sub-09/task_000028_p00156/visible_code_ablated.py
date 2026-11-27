"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0156

"""
import sys
from sys import stdin
from collections import deque
input = stdin.readline


def bfs(field, sx, sy, d=None, q=[]):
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
    if d == None:
        d = [[float('inf')] * X for _ in range(Y)] 
    moats = set()                   

    Q = deque()
    if q == []:
        Q.append((sx, sy))
        d[sy][sx] = 0               
    else:
        Q.extend(q)
    [MASK]
    return False, moats, d


def fill_moat(field, moats):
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
            if (0 <= nx < X) and (0 <= ny < Y):
                if field[ny][nx] == '#':
                    moats.add((nx, ny))


def solve(field):
    start = (0, 0)
    for y, row in enumerate(field):
        if '&' in row:
            start = (row.index('&'), y)

    sx, sy = start
    climb = 0                   
    d = None
    q = []
    while True:
        res, moats, d = bfs(field, sx, sy, d, q) 
        q = list(moats)
        if res is False:
            climb += 1
            fill_moat(field, moats) 
        else:
            break
    return climb


def main(args):
    while True:
        n, m = map(int, input().split())
        if n == 0 and m == 0:
            break


        data = [input().strip('\n') for _ in range(m)]
        field = [list(x) for x in data] 
        result = solve(field)
        print(result)


if __name__ == '__main__':
    main(sys.argv[1:])