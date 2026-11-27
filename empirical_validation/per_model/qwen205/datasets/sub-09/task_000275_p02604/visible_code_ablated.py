import sys
input = sys.stdin.buffer.readline


def RD(): return sys.stdin.read()
def II(): return int(input())
def MI(): return map(int,input().split())
def MF(): return map(float,input().split())
def LI(): return list(map(int,input().split()))
def LF(): return list(map(float,input().split()))
def TI(): return tuple(map(int,input().split()))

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

	for i in range(n):
		aans=10**15
		a=combinations(range(n),i)
		for li in list(a):
			for j in range(1<<i):
				x=[0]
				y=[0]
				for k in range(i):
					if j&1<<k:
						x.append(X[li[k]])
					else:
						y.append(Y[li[k]])
				x=tuple(x)
				y=tuple(y)

				ans=0
				[MASK]
				aans=min(aans,ans)
		print(aans)
	print(0)













































if __name__ == "__main__":
	main()