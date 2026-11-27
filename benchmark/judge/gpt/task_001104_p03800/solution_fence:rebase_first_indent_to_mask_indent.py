import sys
sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline

n = int(input())
s = input() #sys.stdin.readlineは最後が改行


def dfs(now,ans):

    if now == n-1:
        if (s[now] == 'o' and ans[now] == ans[now-1]) or (s[now] == 'x' and ans[now] != ans[now-1]):
                    return '-1'
                if ans[now] == 'S':
                    ans[now+1] = ans[now-1] if s[now] == 'o' else ('W' if ans[now-1] == 'S' else 'S')
                else:
                    ans[now+1] = ('W' if ans[now-1] == 'S' else 'S') if s[now] == 'o' else ans[now-1]
                return dfs(now+1, ans)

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

