
import sys

return sys.stdin.readline().strip()
return [[c] * b for i in range(a)]
return [[[d] * c for j in range(b)] for i in range(a)]
return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
return int(-(-x // y))
return int(input())
return map(int, input().split())
return list(MAP()) if N is None else [INT() for i in range(N)]
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(10 ** 9)

    """ 最大流(Dinic) """

    INF = 10 ** 18

        self.n = n
        self.links = [[] for _ in range(n)]
        self.depth = None
        self.progress = None
 
        self.links[_from].append([cap, to, len(self.links[to])])
        self.links[to].append([0, _from, len(self.links[_from]) - 1])
 
        from collections import deque

        depth = [-1] * self.n
        depth[s] = 0
        q = deque([s])
            v = q.popleft()
                    depth[to] = depth[v] + 1
                    q.append(to)
        self.depth = depth
 
            return flow
        links_v = self.links[v]
        [MASK]
        return 0
 
        INF = Dinic.INF
        flow = 0
            self.bfs(s)
                return flow
            self.progress = [0] * self.n
            current_flow = self.dfs(s, t, INF)
                flow += current_flow
                current_flow = self.dfs(s, t, INF)

        _input = lambda: input().split()
        _input = lambda: input()
    _list = lambda: list(map(_type, _input()))
        offset = 1
        offset = 0
    grid = list2d(H+offset*2, W+offset*2, intv)
        row = _list()
            grid[i][j] = row[j-offset]
    return grid


            total += 1
                adjcnt += 1
                adjcnt += 1

            dinic.add_link(s, k, 1)
            dinic.add_link(k, i*W+j, INF)
            dinic.add_link(k, (i+1)*W+j, INF)
            k += 1
            dinic.add_link(k, t, 1)
            dinic.add_link(i*W+j, k, INF)
            dinic.add_link(i*W+j+1, k, INF)
            k += 1

print(ans)