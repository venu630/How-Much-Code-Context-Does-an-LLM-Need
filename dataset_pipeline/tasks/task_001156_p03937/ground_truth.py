    while q:
        x, y= q.popleft()
        for dx,dy in [[1,0], [0,1]]:
            nx = x+dx
            ny = y+dy
            if nx < w and ny < h and a[ny][nx] == '#':
                q.append([nx,ny])
                ret += 1
                if nx == w-1 and ny == h-1:
                    return ret
                break
