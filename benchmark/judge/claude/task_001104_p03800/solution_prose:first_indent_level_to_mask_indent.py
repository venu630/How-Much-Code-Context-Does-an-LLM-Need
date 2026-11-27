import sys
sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline

n = int(input())
s = input() #sys.stdin.readlineは最後が改行


def dfs(now,ans):

    if now == n-1:
        # Check last animal (n-1): neighbors are ans[n-2] and ans[0]
        neighbors_same_last = (ans[n-2] == ans[0])
        if ans[n-1] == 'S':
            expected_last = 'o' if neighbors_same_last else 'x'
        else:
            expected_last = 'x' if neighbors_same_last else 'o'
        
        # Check animal 0: neighbors are ans[n-1] and ans[1]
        neighbors_same_0 = (ans[n-1] == ans[1])
        if ans[0] == 'S':
            expected_0 = 'o' if neighbors_same_0 else 'x'
        else:
            expected_0 = 'x' if neighbors_same_0 else 'o'
        
        if s[n-1] == expected_last and s[0] == expected_0:
            return ans
        else:
            return '-1'

    if s[now] == 'o' and ans[now] == 'S':
        if ans[now-1] == 'S':
            ans[now+1]= 'S'
            return dfs(now+1,ans)
        else:
            ans[now+1]= 'W'
            return dfs(now+1,ans)
    elif s[now] == 'o' and ans[now] == 'W':
        if ans[now-1] == 'S':
            ans[now+1]= 'W'
            return dfs(now+1,ans)
        else:
            ans[now+1]= 'S'
            return dfs(now+1,ans)
    elif s[now] == 'x' and ans[now] == 'S':
        if ans[now-1] == 'S':
            ans[now+1]= 'W'
            return dfs(now+1,ans)
        else:
            ans[now+1]= 'S'
            return dfs(now+1,ans)
    elif s[now] == 'x' and ans[now] == 'W':
        if ans[now-1] == 'S':
            ans[now+1]= 'S'
            return dfs(now+1,ans)
        else:
            ans[now+1]= 'W'
            return dfs(now+1,ans)

ans = ['A']*n
ANS= ['a']*4

if s[0]=='o':
    ans[:2]=['S','W']
    ans[-1]='W'
    ANS[0] = dfs(0,ans)[:]

    ans[:2]=['S','S']
    ans[-1]='S'
    ANS[1] = dfs(0,ans)[:]

    ans[:2]=['W','S']
    ans[-1]='W'
    ANS[2] = dfs(0,ans)[:]

    ans[:2]=['W','W']
    ans[-1]='S'
    ANS[3] = dfs(0,ans)[:]

else:
    ans[:2]=['S','S']
    ans[-1]='W'
    ANS[0] = dfs(0,ans)[:]

    ans[:2]=['S','W']
    ans[-1]='S'
    ANS[1] = dfs(0,ans)[:]

    ans[:2]=['W','S']
    ans[-1]='S'
    ANS[2] = dfs(0,ans)[:]

    ans[:2]=['W','W']
    ans[-1]='W'
    ANS[3] = dfs(0,ans)[:]

for i in range(4):
    if ANS[i] != '-1':
        print(*ANS[i],sep='')
        exit()

print(-1)

