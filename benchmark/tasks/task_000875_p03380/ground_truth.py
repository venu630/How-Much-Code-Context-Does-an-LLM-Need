	for i,val in enumerate(AA):
		ans11 = val
		tmp = val // 2
		ind = bisect_left(A, tmp)
		tmp = A[ind]

		if tmp == val:
			continue

		#ans = combination(val, tmp)

		#print("{} {} {}".format(ans11, tmp, ans))
		ans1 = ans11
		ans2 = tmp
		break
