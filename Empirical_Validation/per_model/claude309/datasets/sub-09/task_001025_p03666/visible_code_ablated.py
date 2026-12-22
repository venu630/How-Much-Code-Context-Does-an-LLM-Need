import math

n, a, b, c, d = map(int, input().split())
if a > b:
    a,b = b,a




    



def range_and(a, b):
    return  b[0] <= a[0] <= b[1] or b[0] <= a[1] <= b[1]
flag = False

m = (n-1) // 2
cand = [
    [a + 2 * m * d, a + 2 * m * c],
    [a + m * (d - c), a + m * (c - d)],
    [a - 2 * m * c, a - 2 * m * d]
]


[MASK]

nn = (b - a) // d
n -= nn
b -= d * nn
m = (n-1) // 2
cand = [
    [a + 2 * m * d, a + 2 * m * c],
    [a + m * (d - c), a + m * (c - d)],
    [a - 2 * m * c, a - 2 * m * d]
]


if n%2 == 1:
    for u,l in cand:
        if l <= b <= u:
            flag = True
            break
else:
    for l,u in cand:
        if range_and((l, u), (b-d, b-c)):
            flag = True
        if range_and((l, u), (b+c, b+d)):
            flag = True

print('YES' if flag else 'NO')