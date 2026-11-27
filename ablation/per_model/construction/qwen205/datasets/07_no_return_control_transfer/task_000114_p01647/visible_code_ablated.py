from itertools import combinations
import sys
readline = sys.stdin.readline
write = sys.stdout.write
cs = "XX23456789TJQKA"
ss = "SHDC"
def conv(s):
      
c_mp = {}
for i in range(9):
    es = []
    for j in range(5):
        es.append(((i+j)%13)+2)
    xs = tuple(sorted(es))
    c_mp[xs] = es[-1]
c_mp[2, 3, 4, 5, 14] = 5

def calc(p):
    xs = [b for a, b in p]
    xs.sort()
    key = tuple(xs)
    mp = {}
    for x in xs:
        mp[x] = mp.get(x, 0) + 1
    ys = sorted(mp.items(), key = lambda x: (x[1], x[0]), reverse = True)
    m = p[0][0]
    s = (all(a == m for a, b in p))
    if s and xs == [10, 11, 12, 13, 14]:
        # Royal straight flush
          
    if s and key in c_mp:
        # Straight flush
          
    if ys[0][1] == 4:
        # Four of a kind
        p, q = ys
           
    if ys[0][1] == 3 and ys[1][1] == 2:
        # Full house
        p, q = ys
           
    if s:
        # Flush
          
    if key in c_mp:
        # Straight
          
    if ys[0][1] == 3:
        # Three of a kind
        p, q0, q1 = ys
            
    if ys[0][1] == 2 and ys[1][1] == 2:
        # Two pairs
        p0, p1, q = ys
            
    if ys[0][1] == 2:
        # One pair
        p, q0, q1, q2 = ys
             
    # High card
      

def select(C):
    k = None
    for p in combinations(C, r = 5):
        r = calc(p)
        if k is None or k < r:
            k = r
     

def check(A, B, C):
    PA = select(A + C)
    PB = select(B + C)
       

def solve():
    s = readline().strip()
    if s == "#":
         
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
     
while solve():
    ...