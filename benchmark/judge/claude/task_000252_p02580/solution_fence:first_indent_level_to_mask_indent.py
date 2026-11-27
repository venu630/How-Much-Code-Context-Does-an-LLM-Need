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



	
Looking at the code, I need to understand what's happening:

1. The code finds the row with maximum targets (`r_max`, `r_val`) and column with maximum targets (`c_max`, `c_val`).
2. It iterates over all columns `i` paired with the best row `r_val` to find the best combination.
3. The `[MASK]` should do the same but iterating over all rows paired with the best column `c_val`.

The pattern from the first loop:
- For each column `i`, check if there's a target at `(r_val, i)` - if so, subtract 1 (to avoid double counting)
- Update `max_val`

The missing part should iterate over all rows `j` paired with `c_val`:

for j in range(1,h+1):
        if d[(j,c_val)]==1:
            if col[c_val]+row[j]-1>max_val:
                max_val=col[c_val]+row[j]-1
        elif col[c_val]+row[j]>max_val:
            max_val=col[c_val]+row[j]



	print(max_val)

	


	
	
	
		







	












	
	
	





if __name__ == '__main__':
	main()
