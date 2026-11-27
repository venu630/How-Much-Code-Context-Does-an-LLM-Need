import sys
sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline

n = int(input())
s = input() #sys.stdin.readlineは最後が改行


def dfs(now,ans):

        [MASK]

            ans[now+1]= 'S'
            return dfs(now+1,ans)
            ans[now+1]= 'W'
            return dfs(now+1,ans)
            ans[now+1]= 'W'
            return dfs(now+1,ans)
            ans[now+1]= 'S'
            return dfs(now+1,ans)
            ans[now+1]= 'W'
            return dfs(now+1,ans)
            ans[now+1]= 'S'
            return dfs(now+1,ans)
            ans[now+1]= 'S'
            return dfs(now+1,ans)
            ans[now+1]= 'W'
            return dfs(now+1,ans)

ans = ['A']*n
ANS= ['a']*4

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
        print(*ANS[i],sep='')
        exit()

print(-1)