        for i in range(n):
            for j in range(m):
                if i < n - 1 and a[i*2+1][j] == 0:
                    e[(i,j)].add((i+1,j))
                    e[(i+1,j)].add((i,j))
                    ds.append(set([(i,j),(i+1,j)]))
                if j < m - 1 and a[i*2][j] == 0:
                    e[(i,j)].add((i,j+1))
                    e[(i,j+1)].add((i,j))
                    ds.append(set([(i,j),(i,j+1)]))
