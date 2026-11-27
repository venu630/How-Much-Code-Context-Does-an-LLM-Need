import math

n, a, b, c, d = map(int, input().split())
if a > b:
    a,b = b,a

# if c <= (b-a) / (n-1) <= d:
#     print('YES')
# else:
#     print('NO')

# points = [
#     ((-a+b+c*(n-1))/(c+d), (-a+b+c*(n-1))*d/(c+d) + a),
#     ((-a+b+d*(n-1))/(2*d), (a+b+d*(n-1))/2),
#     ((-a+b+c*(n-1))/(2*c), (a+b+c*(n-1))/2),
#     ((-a+b+d*(n-1))/(c+d), (-a+b+d*(n-1))*c/(c+d) + a)
# ]

# def sub_vector(a, b):
#     return [a[i] - b[i] for i in range(len(a))]

# def f(a, b):
#     return a[0] * b[1] + a[1] * b[0]
    
# def is_contained(a, b, c, p):
#     ab = sub_vector(b, a)
#     bp = sub_vector(p, b)
#     bc = sub_vector(c, b)
#     cp = sub_vector(p, c)
#     ca = sub_vector(a, c)
#     ap = sub_vector(p, a)
#     c1 = f(ab, bp)
#     c2 = f(bc, cp)
#     c3 = f(ca, ap)
#     return (c1>=0 and c2>=0 and c3>=0) or (c1<=0 and c2<=0 and c3<=0)

# flag = False

# cands = [
#     [math.ceil(points[0][0]), math.ceil(points[0][1])],
#     [math.ceil(points[0][0]), math.floor(points[0][1])],
#     [math.ceil(points[1][0]), math.floor(points[1][1])],
#     [math.floor(points[1][0]), math.floor(points[1][1])],
#     [math.ceil(points[2][0]), math.ceil(points[2][1])],
#     [math.floor(points[2][0]), math.ceil(points[2][1])],
#     [math.floor(points[3][0]), math.ceil(points[3][1])],
#     [math.floor(points[3][0]), math.floor(points[3][1])],
# ]

# for p in cands:
#     if is_contained(points[0], points[1], points[2], p):
#         flag = True
#     if is_contained(points[3], points[1], points[2], p):
#         flag = True
def range_and(a, b):
    return  b[0] <= a[0] <= b[1] or b[0] <= a[1] <= b[1]
flag = False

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

if flag:
    print('YES')
    exit()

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

