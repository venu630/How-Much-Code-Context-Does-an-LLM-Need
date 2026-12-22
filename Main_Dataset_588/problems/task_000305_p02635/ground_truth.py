	if po[i][0] == "0":
		count += po[i][1]
	else:
		if count != 0:
			pre += 1
		for j in range(po[i][1]):
			j += 1
			for k in range(200*200,j-1,-1):
				if dp[k-j] != 0:
					dp[k] += dp[k-j] * cmb(count-1+j,j) - (k-j)
				dp[k] %= mod
