            if dy[i] == -1 or dx[i] == -1:
                if yorimichi > 0:
                    temp = copy(purchased)
                    if '0' <= field[ny][nx] <= '9':
                        temp.add((nx, ny))
                    Q.append((nx, ny, copy(temp), copy(visited), yorimichi-1, goal))
            else:
                temp = copy(purchased)
                if '0' <= field[ny][nx] <= '9':
                    temp.add((nx, ny))
                Q.append((nx, ny, copy(temp), copy(visited), yorimichi, goal))
