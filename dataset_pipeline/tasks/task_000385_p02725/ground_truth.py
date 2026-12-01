	for j,vol in enumerate(A):
		tmp = vol
		tmpA = A[j:]
		taisl = K - A[-1]
		#print()
		for ii in A[:j]:
			tmpA.append(taisl + A[-1] +  ii)
		tmpans = 0
		#print(tmpA)
		for i,vol in enumerate(tmpA):
			if i == 0:
				tt = vol
				continue
			tmpans += vol - tt
			tt = vol
		#print(tmpans)
		if ans > tmpans:
			ans = tmpans
