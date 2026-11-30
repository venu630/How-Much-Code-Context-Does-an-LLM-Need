import sys
import copy

infty = 10**10


 
def merge(A,left,mid,right):
 
	n1 = mid -left
	n2 = right - mid
 
	L = []
	R = []
 

	# ... 

	i = 0
	j = 0
	cnt = 0
 
	[MASK]

		
 
	return cnt




def mergeSort(A,left,right):

	cnt = 0

	if left+1 < right:

		mid = (left + right) // 2
		cnt += mergeSort(A,left,mid)
		cnt += mergeSort(A,mid,right)
		cnt += merge(A,left,mid,right)

	return cnt


 

def Partition(A,p,r):

 
	# choose pivot
	#A[r],A[r//2] = A[r//2],A[r]
 
	x = A[r][1]
	i = p-1
	for j in range(p,r):
 

	# ... 

	return i+1

# ... 



 
def test():
 
	n = int(sys.stdin.readline())
	deck = []
 

	for i in range(n):
 

		inputs = list(sys.stdin.readline().split())
		inputs[1] = int(inputs[1])
 

	# ... 

	for i in range(n):
		print(f"{deck[i][0]} {deck[i][1]}")
 


if __name__ == "__main__":
	test()