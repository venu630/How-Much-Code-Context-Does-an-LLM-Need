import sys
sys.setrecursionlimit(  )
input = sys.stdin.readline

n = int(input())
s = input() #sys.stdin.readlineは最後が改行


def dfs(now,ans):

    if now == n-1:
        [MASK]

    if s[now] == 'o' and ans[now] == 'S':
        if ans[now-1] == 'S':
             
            return dfs(now+1,ans)
        else:
             
            return dfs(now+1,ans)
    elif s[now] == 'o' and ans[now] == 'W':
        if ans[now-1] == 'S':
             
            return dfs(now+1,ans)
        else:
             
            return dfs(now+1,ans)
    elif s[now] == 'x' and ans[now] == 'S':
        if ans[now-1] == 'S':
             
            return dfs(now+1,ans)
        else:
             
            return dfs(now+1,ans)
    elif s[now] == 'x' and ans[now] == 'W':
        if ans[now-1] == 'S':
             
            return dfs(now+1,ans)
        else:
             
            return dfs(now+1,ans)

ans = ['A']*n
ANS= ['a']*4

if s[0]=='o':
    
    
      

    
    
      

    
    
      

    
    
      

else:
    
    
      

    
    
      

    
    
      

    
    
      

for i in range(4):
    if ANS[i] != '-1':
        print(*ANS[i],sep='')
        exit()

print(-1)