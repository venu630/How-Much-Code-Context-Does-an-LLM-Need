import sys
input = sys.stdin.buffer.readline

#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def RD(): return sys.stdin.read()
def II(): return int(input())
def MI(): return map(int,input().split())
def MF(): return map(float,input().split())
def LI(): return list(map(int,input().split()))
def LF(): return list(map(float,input().split()))
def TI(): return tuple(map(int,input().split()))
# rstrip().decode()

from itertools import combinations
from collections import defaultdict

def main():
	n=II()
	dx=[defaultdict(lambda:-1) for _ in range(n)]
	dy=[defaultdict(lambda:-1) for _ in range(n)]
	X=[]
	Y=[]
	P=[]
	for _ in range(n):
		x,y,p=MI()
		X.append(x)
		Y.append(y)
		P.append(p)
	#print(X,Y,P)

	for i in range(n):
		aans=10**15
		a=combinations(range(n),i)
		for li in list(a):
			#print(li)
			for j in range(1<<i):
				x=[0]
				y=[0]
				for k in range(i):
					if j&1<<k:
						x.append(X[li[k]])
					else:
						y.append(Y[li[k]])
				#print(i,j,k)
				#print(x,y)
				x=tuple(x)
				y=tuple(y)

				ans=0
                ans=0
                for idx in range(n):
                    min_dist = float('inf')
                    closest_power = 0
                    for k in range(i):
                        if j & (1 << k):
                            dist = abs(X[idx] - x[k+1]) + abs(Y[idx] - y[k+1])
                        else:
                            dist = abs(X[idx] - x[k+1]) + abs(Y[idx] - y[k+1])
                        if dist < min_dist:
                            min_dist = dist
                            closest_power = P[li[k]]
                        elif dist == min_dist:
                            closest_power = 0
                    ans += closest_power
				aans=min(aans,ans)
		print(aans)
	print(0)













































if __name__ == "__main__":
	main()
