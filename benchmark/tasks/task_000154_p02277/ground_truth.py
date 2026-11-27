	for k in range(left,right):

		cnt += 1

		if L[i][1] <= R[j][1]:
			A[k] = L[i]
			i = i + 1
		else:
			A[k] = R[j]
			j = j + 1
