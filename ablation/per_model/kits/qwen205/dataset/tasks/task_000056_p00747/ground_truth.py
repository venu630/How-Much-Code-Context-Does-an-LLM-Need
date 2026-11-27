            if i%2 == 0: #横方向の壁
                data = iip(True)
                y = i // 2
                for j in range(w-1):
                    x1 = j
                    x2 = j + 1
                    if data[j] == 0:
                        edge[x1, y].append((x2, y))
                        edge[x2, y].append((x1, y))

            else: # 縦方向の壁
                data = iip()
                y1 = i // 2
                y2 = y1 + 1
                for j in range(w):
                    x = j
                    if data[j] == 0:
                        edge[x, y1].append((x, y2))
                        edge[x, y2].append((x, y1))
