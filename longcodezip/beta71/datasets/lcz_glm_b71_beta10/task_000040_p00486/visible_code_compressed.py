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

# ... 


def make_leny(avy, yi):

  # ... 

for i in range(n):
  xi = xlst[i]

  # ... 

  sumx = sx * 2 - xi
  avx1 = sumx // num - 1
  avx2 = avx1 + 1
  avx3 = avx2 + 1
 
  sumy = sy * 2 - yi
  avy1 = sumy // num - 1
  avy2 = avy1 + 1
  avy3 = avy2 + 1
  

  # ... 

  if lent <= ans:
    [MASK]

    ans = lent
print(ans)
print(ansx, ansy)