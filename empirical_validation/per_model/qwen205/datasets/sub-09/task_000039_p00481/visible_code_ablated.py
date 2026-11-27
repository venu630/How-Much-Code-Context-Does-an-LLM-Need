"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0558

"""
import sys
from sys import stdin
from collections import deque
input = stdin.readline


def bfs(field, sx, sy, gx, gy):
    dy = [-1, 1, 0, 0]
    dx = [0, 0, -1, 1]

    Y = len(field)
    X = len(field[0])
    d = [[float('inf')] * X for _ in range(Y)] 

    Y = len(field)
    X = len(field[0])

    Q = deque()
    Q.append((sx, sy))
    d[sy][sx] = 0               
    [MASK]
    return d[gy][gx]


def find_mark(data):
    founds = []
    if 'S' in data:
        founds.append(['S', data.index('S')])
    if '1' in data:
        founds.append(['1', data.index('1')])
    if '2' in data:
        founds.append(['2', data.index('2')])
    if '3' in data:
        founds.append(['3', data.index('3')])
    if '4' in data:
        founds.append(['4', data.index('4')])
    if '5' in data:
        founds.append(['5', data.index('5')])
    if '6' in data:
        founds.append(['6', data.index('6')])
    if '7' in data:
        founds.append(['7', data.index('7')])
    if '8' in data:
        founds.append(['8', data.index('8')])
    if '9' in data:
        founds.append(['9', data.index('9')])
    return founds

def solve(field, N):
    pos = [[None, None] for _ in range(N+1)]
    for y, row in enumerate(field):
        res = find_mark(row)
        for mark, x in res:
            if mark is not None:
                if mark == 'S':
                    pos[0] = [x, y]
                else:
                    pos[int(mark)] = [x, y]

    total_move = 0
    start = pos[0]
    for goal in pos[1:]:
        sx, sy = start
        gx, gy = goal
        res = bfs(field, sx, sy, gx, gy)
        total_move += res
        start = goal

    return total_move


def main(args):
    H, W, N = map(int, input().split())
    data = [input().strip('\n') for _ in range(H)]
    field = [list(x) for x in data] 
    result = solve(field, N)
    print(result)


if __name__ == '__main__':
    main(sys.argv[1:])