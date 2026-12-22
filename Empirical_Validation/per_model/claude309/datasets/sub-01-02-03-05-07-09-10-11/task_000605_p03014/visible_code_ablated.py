sys.setrecursionlimit(10**7)
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
  h,w=LI()
  s=[S()for _ in range(h)]
  L=[[0for _ in range(w)]for __ in range(h)]
  R=[[0for _ in range(w)]for __ in range(h)]
  D=[[0for _ in range(w)]for __ in range(h)]
  U=[[0for _ in range(w)]for __ in range(h)]
    [MASK]
      if s[i][j]=='#':
        R[i][j]=0
        
      if i==h-1:
        D[i][j]=1
      if j==w-1:
        R[i][j]=1
      if i!=h-1 and j!=w-1:
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
  ans=0
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
   
print(main())
sys.setrecursionlimit(10**7)
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
  h,w=LI()
  s=[S()for _ in range(h)]
  L=[[0for _ in range(w)]for __ in range(h)]
  R=[[0for _ in range(w)]for __ in range(h)]
  D=[[0for _ in range(w)]for __ in range(h)]
  U=[[0for _ in range(w)]for __ in range(h)]
      if s[i][j]=='#':
        L[i][j]=0
        
      if i==0:
        U[i][j]=1
      if j==0:
        L[i][j]=1
      if i!=0 and j!=0:
        L[i][j]=L[i][j-1]+1
        U[i][j]=U[i-1][j]+1
      if s[i][j]=='#':
        R[i][j]=0
        
      if i==h-1:
        D[i][j]=1
      if j==w-1:
        R[i][j]=1
      if i!=h-1 and j!=w-1:
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
  ans=0
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
   
print(main())