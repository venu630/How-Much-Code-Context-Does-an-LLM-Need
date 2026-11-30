# ... 



 
def calc(p):

    xs = [b for a, b in p]
    xs.sort()
    key = tuple(xs)
    mp = {}

    # ... 

        return [9, 0]
    if s and key in c_mp:

        # Straight flush
        return [8, c_mp[key]]
    if ys[0][1] == 4:
        # Four of a kind
        p, q = ys

        return [7, (p[0], q[0])]
    if ys[0][1] == 3 and ys[1][1] == 2:
        # Full house
        p, q = ys
        return [6, (p[0], q[0])]
    if s:

        # Flush
        return [5, xs[::-1]]

    # ... 





def solve():
    s = readline().strip()
    if s == "#":
        return False
    *A, = map(conv, s.split())
    *B, = map(conv, readline().split())
    *C, = map(conv, readline().split())
    E = [[1]*15 for i in range(4)]
    for p, q in A + B + C:
        E[p][q] = 0
    cnt = su = 0
    for i0 in range(4):
        [MASK]
    write("%.16f\n" % (cnt / su))
    return True
while solve():
    ...