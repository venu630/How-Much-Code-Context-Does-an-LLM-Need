import sys
from heapq import heappush, heappop
from collections import defaultdict

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

in_n = lambda: int(readline())
in_nn = lambda: map(int, readline().split())
in_s = lambda: readline().rstrip().decode('utf-8')
in_nl = lambda: list(map(int, readline().split()))
in_nl2 = lambda H: [in_nl() for _ in range(H)]
in_map = lambda: [s == ord('.') for s in readline() if s != ord('\n')]
in_map2 = lambda H: [in_map() for _ in range(H)]
in_all = lambda: map(int, read().split())

INF = 10**18


class HeapSet:
    def __init__(self):
        self.minQue = []
        self.maxQue = []
        self.counter = defaultdict(lambda: 0)

    def insert(self, x):
        heappush(self.minQue, x)
        heappush(self.maxQue, -x)
        self.counter[x] += 1

    def delete(self, x):
        self.counter[x] = max(0, self.counter[x] - 1)

    def get_max(self):
        while self.maxQue and self.counter[-self.maxQue[0]] == 0:
            heappop(self.maxQue)
        return -self.maxQue[0] if self.maxQue else None

    def get_min(self):
        while self.minQue and self.counter[self.minQue[0]] == 0:
            heappop(self.minQue)
        return self.minQue[0] if self.minQue else None

    def __str__(self):

        min = []
        sl = sorted(list(set(self.minQue)))
        for i in range(len(sl)):
            if self.counter[sl[i]]:
                min += [sl[i]] * self.counter[sl[i]]

        return min.__str__()


def main():

    N, C = in_nn()
    xv = []

    for i in range(N):
        x, v = in_nn()
        xv.append((x, v))

    if N == 1:
        ans = 0
        x, v = xv[0]
        ans = max(ans, v - min(x, C - x))
        print(ans)
        exit()

    xv.sort()

    tsum = [0] * (N + 1)
    for i in range(N):
        tsum[i + 1] = tsum[i] + xv[i][1]

    for i in range(N):
        tsum[i + 1] -= xv[i][0]

    dmin = defaultdict(lambda: INF)
    dmin[0] = 0
    for i in range(1, N + 1):
        dmin[tsum[i]] = min(dmin[tsum[i]], xv[i - 1][0])

    rev_tsum = [0] * (N + 1)
    for i in range(N):
        rev_tsum[i + 1] = rev_tsum[i] + xv[N - 1 - i][1]

    for i in range(N):
        rev_tsum[i + 1] -= C - xv[N - 1 - i][0]

    heap = HeapSet()

    for i in range(N + 1):
        heap.insert(tsum[i])

    # print(tsum)
    # print(rev_tsum)
    # print(dmin)

    ans = 0
    for j in range(N + 1):
        if j > 0:
            # remove sushi that overlap (clockwise sushi i where x[i-1] >= x[N-j])
            # sushi N-j is the leftmost counterclockwise sushi
            heap.delete(tsum[N - j + 1] if N - j + 1 <= N else tsum[N])
            # actually remove tsum values for i where clockwise reaches into ccw territory
            heap.delete(tsum[N - j + 1])

        best_cw = heap.get_max()
        if best_cw is not None:
            if j == 0:
                ans = max(ans, best_cw)
            else:
                ccw_dist = C - xv[N - j][0]
                ans = max(ans, best_cw + rev_tsum[j] - min(xv[N-j-(N-j)][0] if False else 0, ccw_dist))
                ans = max(ans, rev_tsum[j])
                ans = max(ans, best_cw + rev_tsum[j] - ccw_dist)

    print(ans)


if __name__ == '__main__':
    main()
