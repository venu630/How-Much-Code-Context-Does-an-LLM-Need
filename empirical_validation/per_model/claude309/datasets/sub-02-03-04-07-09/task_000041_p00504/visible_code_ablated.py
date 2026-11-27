"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0581
"""
import sys
from sys import stdin
from collections import deque
from copy import copy
from collections import defaultdict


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
            gift = 0
            for gx, gy in purchased:
                gift += int(field[gy][gx])
                max_gift = gift
            field[cy][cx] = '@'
        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]
                goal = True
                
            key = '-'.join(map(str, (cx, cy)))
                

            [MASK]
     



    K = 3


    H, W, K = map(int, input().split())
    data = [input().strip('\n') for _ in range(H)]
    field = [list(x) for x in data] 
    result = solve(field, K)
    print(result)


    main(sys.argv[1:])