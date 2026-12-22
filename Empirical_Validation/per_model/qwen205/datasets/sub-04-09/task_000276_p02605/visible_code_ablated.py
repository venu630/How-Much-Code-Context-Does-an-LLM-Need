import sys
sysread = sys.stdin.buffer.readline
read = sys.stdin.buffer.read
sys.setrecursionlimit(10**7)
import bisect

INF = 1 << 50

def calc(Asum, Bsum, A, B, ans, ope = 1):
        return ans

    B_ = [val for val, _ in Bsum]
    for asum, ai in Asum:
        bi = bisect.bisect_left(B_, asum)
        [MASK]
    return ans

def calc_line(Asum, Bsum, A, B, ans):
        return ans

    B_ = [val for val, _ in Bsum]
    for asum, ai in Asum:
        bi = bisect.bisect_left(B_, asum)
        while True:
            try:
                val = B_[bi]
            except:
                break
                bi2 = Bsum[bi][1]
                x1, y1 = A[ai]
                x2, y2 = B[bi2]
                    time = y2 - y1
                    time = x2 - x1
                    bi += 1
                    continue
                ans = min(ans, time*5)
                break
            bi += 1
    return ans

def run():
    U, D, R, L = [],[],[],[]
    N = int(sysread())
    for i in range(N):
        x,y,u = input().split()
        x,y = int(x), int(y)
            U.append((x,y))
            D.append((x,y))
            R.append((x,y))
            L.append((x,y))

    ans = INF
    Usum = sorted([(x+y, i) for i, (x,y) in enumerate(U)])
    Rsum = sorted([(x+y, i) for i, (x,y) in enumerate(R)])
    ans = calc(Usum, Rsum, U, R, ans, ope=-1)

    Dsum = sorted([(x + y, i) for i, (x, y) in enumerate(D)])
    Lsum = sorted([(x + y, i) for i, (x, y) in enumerate(L)])
    ans = calc(Dsum, Lsum, D, L, ans, ope=1)

    Usub = sorted([(x - y, i) for i, (x, y) in enumerate(U)])
    Lsub = sorted([(x - y, i) for i, (x, y) in enumerate(L)])
    ans = calc(Usub, Lsub, U, L, ans, ope=1)

    Dsub = sorted([(x - y, i) for i, (x, y) in enumerate(D)])
    Rsub = sorted([(x - y, i) for i, (x, y) in enumerate(R)])
    ans = calc(Dsub, Rsub, D, R, ans, ope=-1)

    UU = sorted([(x, i) for i, (x,y) in enumerate(U)])
    DD = sorted([(x, i) for i, (x, y) in enumerate(D)])
    ans = calc_line(UU, DD, U, D, ans)

    RR = sorted([(y, i) for i, (x, y) in enumerate(R)])
    LL = sorted([(y, i) for i, (x, y) in enumerate(L)])
    ans = calc_line(RR, LL, R, L, ans)

        print('SAFE')
        print(int(ans))



    run()