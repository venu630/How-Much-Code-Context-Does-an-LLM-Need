import sys,math
from collections import deque,defaultdict
import operator as op
from functools import reduce
sys.setrecursionlimit(10**6) 

I=sys.stdin.readline

 #s="abcdefghijklmnopqrstuvwxyz"

"""
x_move=[-1,0,1,0,-1,1,1,-1]
y_move=[0,1,0,-1,1,1,-1,-1]
"""
def ii():
	return int(I().strip())
def li():
	return list(map(int,I().strip().split()))
def mi():
	return map(int,I().strip().split())

def ncr(n, r):
    r = min(r, n-r)
    numer = reduce(op.mul, range(n, n-r, -1), 1)
    denom = reduce(op.mul, range(1, r+1), 1)
    return numer // denom

def gcd(x, y):
    while y:
        x, y = y, x % y
    return x


	
	

	

def main():
	h,w,m=mi()

	row=defaultdict(int)
	col=defaultdict(int)

	d=defaultdict(int)
	for _ in range(m):
		x,y=mi()
		d[(x,y)]=1
		row[x]+=1
		col[y]+=1


	r_max=max(row.values())
	c_max=max(col.values())
	r_val=0
	c_val=0
	
	for i in row:
		if row[i]==r_max:
			r_val=i
			break

	for j in col:
		if col[j]==c_max:
			c_val=j
			break



	#print(r_val,c_val)
	max_val=-1

	for i in range(1,w+1):
		if d[(r_val,i)]==1:
			if row[r_val]+col[i]-1>max_val:
				max_val=row[r_val]+col[i]-1
		elif row[r_val]+col[i]>max_val:
			max_val=row[r_val]+col[i]



	
    # Check if there's a possibility that the maximum is achieved by a row and column that don't intersect at a target
    # We need to check if there exists any (r, c) such that row[r] == r_max and col[c] == c_max and (r,c) is not a target
    # If such a pair exists, then max_val could be r_max + c_max
    # Otherwise, the maximum is r_max + c_max - 1
    
    found = False
    for r in row:
        if row[r] == r_max:
            for c in col:
                if col[c] == c_max:
                    if (r, c) not in d:
                        found = True
                        break
            if found:
                break
    
    if found:
        max_val = max(max_val, r_max + c_max)
    else:
        max_val = max(max_val, r_max + c_max - 1)



	print(max_val)

	


	
	
	
		







	












	
	
	





if __name__ == '__main__':
	main()
