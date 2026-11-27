            while len(queue):
                y, x = queue.popleft()
                for i in range(4):
                    for k in range(1,K+1):
                        nx, ny = x + k*[1, 0, -1, 0][i], y + k*[0, 1, 0, -1][i]
                        if (0 <= nx < w and 0 <= ny < h and maze[ny][nx] != '@'):
                            if distance[ny][nx] <= distance[y][x] + 1:
                                continue
                            queue.append((ny, nx))
                            distance[ny][nx] = distance[y][x] + 1
                        else:
                            break
