from bisect import bisect_left as bl
INF = 10 ** 20
w, h = map(int, input().split())
n = int(input())
xlst = []
ylst = []
for i in range(n):
  x, y = map(int,input().split())
  xlst.append(x)
  ylst.append(y)

sorted_xlst = sorted(xlst)
sorted_ylst = sorted(ylst)
accx = accy = 0
cum_sum_xlst = []
cum_sum_ylst = []

for i in range(n):
  accx += sorted_xlst[i]
  accy += sorted_ylst[i]
  cum_sum_xlst.append(accx)
  cum_sum_ylst.append(accy)

#print(cum_sum_xlst)
#print(cum_sum_ylst)
sx = accx
sy = accy

num = n * 2 - 1

ans = INF
ansx = 10 ** 10
ansy = 10 ** 10

def make_lenx(avx, xi):
  px = bl(sorted_xlst, avx)
    lenx = (avx * px - cum_sum_xlst[px - 1]) * 2 + (sx - cum_sum_xlst[px - 1] - avx * (n - px)) * 2 - abs(xi - avx)
    lenx = (sx - avx * n) * 2 - abs(xi - avx)
#  print("px:",px,"avx:",avx,"lenx:",lenx)
  return lenx
def make_leny(avy, yi):
  py = bl(sorted_ylst, avy)
    leny = (avy * py - cum_sum_ylst[py - 1]) * 2 + (sy - cum_sum_ylst[py - 1] - avy * (n - py)) * 2 - abs(yi - avy)
    leny = (sy - avy * n) * 2 - abs(yi - avy)
#  print("py:",py,"avy:",avy,"leny:",leny)
  return leny

for i in range(n):
  xi = xlst[i]
  yi = ylst[i]
  
  sumx = sx * 2 - xi
  avx1 = sumx // num - 1
  avx2 = avx1 + 1
  avx3 = avx2 + 1

  sumy = sy * 2 - yi
  avy1 = sumy // num - 1
  avy2 = avy1 + 1
  avy3 = avy2 + 1
  
  lenx1, lenx2, lenx3 = make_lenx(avx1, xi), make_lenx(avx2, xi), make_lenx(avx3, xi)
  leny1, leny2, leny3 = make_leny(avy1, yi), make_leny(avy2, yi), make_leny(avy3, yi)

  lenx = min(lenx1, lenx2, lenx3)
  leny = min(leny1, leny2, leny3)
  
    avx = avx1
    avx = avx2
    avx = avx3

    avy = avy1
    avy = avy2
    avy = avy3


#  print(lenx, leny, avx, avy)
  lent = lenx + leny
  
    [MASK]
    ans = lent
print(ans)
print(ansx, ansy)