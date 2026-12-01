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



	
for i in range(1, h + 1):
        if d[(i, c_val)] == 1:
            if row[i] + col[c_val] - 1 > max_val:
                max_val = row[i] + col[c_val] - 1
        elif row[i] + col[c_val] > max_val:
            max_val = row[i] + col[c_val]

    if row[r_val] + col[c_val] - d[(r_val, c_val)] == max_val:
        pass
    else:
        ok = False
        for i in row:
            if row[i] == r_max:
                for j in col:
                    if col[j] == c_max and d[(i, j)] == 0:
                        ok = True
                        break
                if ok:
                    break
        if ok:
            max_val = r_max + c_max
        else:
            max_val = r_max + c_max - 1



	print(max_val)

	


	
	
	
		







	












	
	
	





if __name__ == '__main__':
	main()
