"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0581
"""
import sys
from sys import stdin
from collections import deque
from copy import copy
from collections import defaultdict
input = stdin.readline


def solve(field, K):
    dy = [-1, 1, 0, 0]
    dx = [0, 0, -1, 1]
    Y = len(field)
    X = len(field[0])
    yorimichi = K
    purchased = set()
    visited = defaultdict(int)
    max_gift = 0

    goal = False
    Q = deque()
    Q.append((0, 0, copy(purchased), copy(visited), yorimichi, goal))
    while Q:
        cx, cy, purchased, visited, yorimichi, goal= Q.popleft()        
        key = '-'.join(map(str, (cx, cy)))
        visited[key] += 1
        if goal == True:
            gift = 0
            for gx, gy in purchased:
                gift += int(field[gy][gx])
            if gift > max_gift:
                max_gift = gift
        if not '0' <= field[cy][cx] <= '9':
            field[cy][cx] = '@'
        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]
            if nx == X-1 and ny == Y-1:
                goal = True
            if (not 0 <= nx < X) or (not 0 <= ny < Y) or field[ny][nx] == '#':
                continue
            key = '-'.join(map(str, (cx, cy)))
            if visited[key] > 2:
                continue

            [MASK]
    return max_gift


def main(args):

    K = 3


    H, W, K = map(int, input().split())
    data = [input().strip('\n') for _ in range(H)]
    field = [list(x) for x in data] 
    result = solve(field, K)
    print(result)


if __name__ == '__main__':
    main(sys.argv[1:])