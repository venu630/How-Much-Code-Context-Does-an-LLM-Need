    for _ in range(n):
        x1, y1, x2, y2 = [int(i) for i in input().split()]
        if x1 > x2 or y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1
        if x1 == x2:
            segs.append((x1, Action.SEARCH, (y1, y2)))
        else:
            segs.append((x1, Action.ADD, y1))
            segs.append((x2, Action.REMOVE, y2))
