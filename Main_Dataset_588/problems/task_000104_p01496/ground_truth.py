            while que:
                x, y, k = que.popleft()
                v = DA[k][0]
                c = S[y][x]
                if c == '#':
                    D[v] = L
                else:
                    D[v] = ss.index(c)
                for e, (dx, dy) in enumerate(dd):
                    nx = x + dx; ny = y + dy
                    if not 0 <= nx < W or not 0 <= ny < H or S[ny][nx] == '.' or used[ny][nx]:
                        continue
                    used[ny][nx] = 1
                    que.append((nx, ny, DG[k][e]))
