	while right > left+1:
		mid = (right+left) // 2
		s = 0
		for i in range(n):
			if(a[i] * f[i] > mid):
				s += a[i] - mid//f[i]
		if(s > k):
			left = mid
		else:
			right  = mid
