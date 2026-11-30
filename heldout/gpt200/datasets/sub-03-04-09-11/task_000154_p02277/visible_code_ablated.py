import sys
import copy

infty = 10**10


	n1=mid-left
	n2=right-mid

	L= []
	R= []

	for i in range(n1):
		L.append(A[left+i])
	for i in range(n2):
		R.append(A[mid+i])

	eInfty= ['X',infty]
	L.append(eInfty)
	R.append(eInfty)

	i=0
	j=0
	cnt=0

	[MASK]
		

	return cnt



	cnt=0


		mid= (left+right)//2
		cnt+=mergeSort(A,left,mid)
		cnt+=mergeSort(A,mid,right)
		cnt+=merge(A,left,mid,right)

	return cnt




	x=A[r][1]
	i=p-1
	for j in range(p,r):


			i+=1
			A[i],A[j]=A[j],A[i]

	A[i+1],A[r]=A[r],A[i+1]

	return i+1



		q=Partition(A,p,r)
		Quicksort(A,p,q-1)
		Quicksort(A,q+1,r)


	for i in range(len(M)):


			return False

	return True


	n=int(sys.stdin.readline())
	deck= []

	for i in range(n):

		inputs=list(sys.stdin.readline().split())
		inputs[1]=int(inputs[1])

		deck.append(inputs)

	original=copy.deepcopy(deck)
	result=mergeSort(original,0,n)

	Quicksort(deck,0,n-1)

		print("Stable")
		print("Not stable")

	for i in range(n):
		print(f"{deck[i][0]} {deck[i][1]}")


	test()