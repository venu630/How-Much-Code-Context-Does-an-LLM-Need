# import copy
from bisect import bisect_left, bisect_right
import heapq
 

# ... 

input = sys.stdin.readline
 

# ... 




def nck(n, k, kaijyo):
    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD




def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD

# ... 



def kaijyo(n):
    ret = [1]
    for i in range(1, n + 1):
        ret.append((ret[-1] * i)% MOD)
    return ret

# ... 



class TwoDimGrid:
    # 2次元座標 -> 1次元

# ... 






    def search_each(self, x, y):
        grid = self.grid
        d = deque()
        d.append((x,y))
        dist = [INF for i in range(self.size)]
        # print(x,y, self.size, self.pos(x,y))
        dist[self.pos(x,y)] = 0
        move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ret = 0
        [MASK]

        return max([r for r in dist if r != INF])




def solve():
    h, w = getList()
    G = TwoDimGrid(h, w)
    G.search()
    return





def main():
    n = getN()
    for _ in range(n):
        solve()


if __name__ == "__main__":
    # main()
    solve()