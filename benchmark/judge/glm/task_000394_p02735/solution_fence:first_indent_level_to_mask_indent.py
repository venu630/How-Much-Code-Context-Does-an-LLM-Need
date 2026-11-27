import bisect
import math
from collections import deque

def sRaw():
    return input().rstrip("\r")


def iRaw():
    return int(input())


def ssRaw():
    return input().split()


def isRaw():
    return list(map(int, ssRaw()))


INF = 1 << 29

DIV = (10**9) + 7


def mod_inv_prime(a, mod=DIV):
    return pow(a, mod-2, mod)


def ncr(n, r, mod=DIV):
	r = min(r, n-r)
	ret = 1
	for i in range(1, r+1):
		ret = ret * (n-i+1) % mod
		ret = ret * mod_inv(i, mod) % mod
	return ret


def mod_inv(a, b):
    r = a
    w = b
    u = 1
    v = 0
    while w != 0:
        t = r//w
        r -= t*w
        r, w = w, r
        u -= t*v
        u, v = v, u
    return (u % b+b) % b


def CONV_TBL(max, mod=DIV):
    fac, finv, inv = [0]*max, [0]*max, [0]*max
    fac[0] = fac[1] = 1
    finv[0] = finv[1] = 1
    inv[1] = 1
    for i in range(2, max):
        fac[i] = fac[i-1]*i % mod
        inv[i] = mod - inv[mod % i] * (mod//i) % mod
        finv[i] = finv[i-1]*inv[i] % mod

    class CONV:
        def __init__(self):
            pass

        def ncr(self, n, k):
            if(n < k):
                return 0
            if(n < 0 or k < 0):
                return 0
            return fac[n]*(finv[k]*finv[n-k] % mod) % mod
    return CONV()


def matchAB(a,b):
    #print ("matching",a,b)
    tmp = -1
    tmp_res =""
    for ai_start in range(len(a)):
        ai = ai_start
        notMached= False
        for bi,bc in enumerate(b):
            ac = a[ai]
            if ac!="?" and bc!="?" and ac!=bc:
                notMached = True
                break
            ai+=1
            if ai == len(a):
                if bi!=len(b):
                    tmp_res = b[bi+1:]
                break
        
        if notMached == False:
            tmp = ai_start
            if ai != len(a):
                tmp_res = a[ai+1:]  
            break
    if tmp == -1:
        #print(a+b, tmp, tmp_res)
        return a+b
    else:
        ans = a[:ai_start]
        for aidx in range(ai_start, ai_start+ min(len(a)-ai_start,len(b))):
            if a[aidx]=="?":
                ans += b[aidx-ai_start]
            else:
                ans+=a[aidx]
        #print (ans,tmp,tmp_res)
        return ans+tmp_res

def matchABC(a,b,c):
    s = matchAB(matchAB(a, b), c)
    #print(s)
    return len(s)

def isReach(ss):
    W = len(ss[0])
    H = len(ss)
    qu = deque()

    qu.append([0,0,[1 if ss[0][0]=="#" else 0]])
    ans = INF
    visited = [[False]*W for _ in range(H)]
    if ss[0][0] == '#':
        return 1
    visited[0][0] = True
    qu.append([0,0,0])
    dirs = [[0,1],[1,0]]
    while qu:
        r,c, cnt = qu.popleft()
        if r == H-1 and c == W-1:
            ans = cnt
            break
        for dr,dc in dirs:
            nr = r+dr
            nc = c+dc
            if 0<=nr<H and 0<=nc<W and not visited[nr][nc]:
                if ss[nr][nc] == '#':
                    if ss[r][c] == '.':
                        visited[nr][nc] = True
                        qu.append([nr,nc,cnt+1])
                else:
                    visited[nr][nc] = True
                    qu.append([nr,nc,cnt])
    else:
        ans = 0
    return ans
    return ans

def main():
    H,W  =isRaw()
    ss = [sRaw() for _ in range(H)]
    return isReach(ss)
    
if __name__ == "__main__":
    print(main())
