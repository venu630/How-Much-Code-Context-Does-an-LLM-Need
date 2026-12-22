import heapq
    inf = float('inf')

    d = [inf for i in range(v)]
    d[s] = 0

    q = [[0,s]]
    heapq.heapify(q)

    [MASK]
    return d

    route = [e]
    a = d[e]
                route.append(path[e][i][1])
                a -= path[e][i][0]
                e = path[e][i][1]
                break
    route.reverse()
    return route

        self.par = [-1] * n
        self.rank = [0] * n

            return x
            self.par[x] = self.find(self.par[x])
            return self.par[x]

        x = self.find(x)
        y = self.find(y)
                x,y = y,x
                self.rank[x] += 1
            self.par[x] += self.par[y]
            self.par[y] = x

        return self.find(x) == self.find(y)

        return -self.par[self.find(x)]

  input()

    a,b = map(int, input().split())
    l[a-1].append([1,b-1])
    l[b-1].append([1,a-1])




        l[x].pop(i)
        break
        l[y].pop(i)
        break


        u.unite(i,l[i][j][1])


    print('Fennec')
    print('Snuke')