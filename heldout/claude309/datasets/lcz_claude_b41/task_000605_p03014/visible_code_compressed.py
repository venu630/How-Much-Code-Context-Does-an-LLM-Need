# ... 







 
def main():
  h,w=LI()

  s=[S() for _ in range(h)]
 
  L=[[0 for _ in range(w)]for __ in range(h)]
  R=[[0 for _ in range(w)]for __ in range(h)]
  D=[[0 for _ in range(w)]for __ in range(h)]
  U=[[0 for _ in range(w)]for __ in range(h)]
 
  for i in range(h):
    [MASK]

 
  for i in range(h)[::-1]:
    for j in range(w)[::-1]:
      if s[i][j]=='#':
        R[i][j]=0
        continue
 

      if i==h-1:
        D[i][j]=1
 

      if j==w-1:
        R[i][j]=1
 

      if i!=h-1 and j!=w-1:
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
 

  ans=0
  for i in range(h):
    for j in range(w):
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
 
  return ans
 
# main()
print(main())
import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,queue,copy
 

  # ... 







 
def main():
  h,w=LI()

  s=[S() for _ in range(h)]
 
  L=[[0 for _ in range(w)]for __ in range(h)]
  R=[[0 for _ in range(w)]for __ in range(h)]
  D=[[0 for _ in range(w)]for __ in range(h)]
  U=[[0 for _ in range(w)]for __ in range(h)]
 
  for i in range(h):
    for j in range(w):
      if s[i][j]=='#':
        L[i][j]=0
        continue
 

  # ... 

      if i!=h-1 and j!=w-1:
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
 
  ans=0
  for i in range(h):
    for j in range(w):
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
 
  return ans
 
# main()

  # ... 