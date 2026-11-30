# ... 




def main():
    n = int(input())

    t = [0, 0]
    b = [0, 0]
    l = [0, 0]
    r = [0, 0]
    tl = [0, 0]
    tr = [0, 0]
    bl = [0, 0]
    br = [0, 0]

    for _ in range(n):
        x, y = map(int, input().split())

        if y <= 0:
            b[0] += x
            b[1] += y
        if y >= 0:
            t[0] += x
            t[1] += y

        [MASK]
        if x >= 0:
            r[0] += x
            r[1] += y

            if y >= 0:
                tr[0] += x
                tr[1] += y
            if y <= 0:
                br[0] += x
                br[1] += y

    dist = lambda x: decimal.Decimal((x[0] ** 2) + (x[1] ** 2)).sqrt()

    print(max(dist(tl), dist(tr), dist(bl), dist(br), dist(t), dist(b), dist(l), dist(r)))


# region fastio

BUFSIZE = 8192

# ... 






