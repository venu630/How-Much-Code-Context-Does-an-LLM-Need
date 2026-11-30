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
 

# ... 

for i in range(n):
  accx += sorted_xlst[i]
  accy += sorted_ylst[i]
  cum_sum_xlst.append(accx)
  cum_sum_ylst.append(accy)
 

#print(cum_sum_xlst)
#print(cum_sum_ylst)
sx = accx

# ... 

ans = INF
ansx = 10 ** 10
ansy = 10 ** 10

# ... 


def make_leny(avy, yi):

  # ... 

for i in range(n):
  xi = xlst[i]

  # ... 

  if lent <= ans:
    [MASK]

    ans = lent
print(ans)
print(ansx, ansy)