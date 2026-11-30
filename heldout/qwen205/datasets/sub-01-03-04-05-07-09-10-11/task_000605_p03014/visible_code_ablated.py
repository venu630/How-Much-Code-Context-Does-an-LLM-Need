sys.setrecursionlimit(10**7)
inf=10**20
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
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
        R[i][j]=0
        
        D[i][j]=1
        R[i][j]=1
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
  ans=0
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
   
print(main())
sys.setrecursionlimit(10**7)
inf=10**20
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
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
        L[i][j]=0
        
        U[i][j]=1
        L[i][j]=1
        L[i][j]=L[i][j-1]+1
        U[i][j]=U[i-1][j]+1
        R[i][j]=0
        
        D[i][j]=1
        R[i][j]=1
        R[i][j]=R[i][j+1]+1
        D[i][j]=D[i+1][j]+1
  ans=0
      ans=max(ans,R[i][j]+L[i][j]+U[i][j]+D[i][j]-3)
   
print(main())