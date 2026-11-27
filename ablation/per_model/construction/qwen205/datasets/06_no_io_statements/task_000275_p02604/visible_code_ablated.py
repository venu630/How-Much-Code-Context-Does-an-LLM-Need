import sys
input = sys.stdin.buffer.readline

#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def RD(): return 
def II(): return int()
def MI(): return map(int,.split())
def MF(): return map(float,.split())
def LI(): return list(map(int,.split()))
def LF(): return list(map(float,.split()))
def TI(): return tuple(map(int,.split()))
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
				[MASK]
				aans=min(aans,ans)
		
	













































if __name__ == "__main__":
	main()