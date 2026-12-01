	if len(str(max(a,b,c))) > 8 and len(str(max(a,b,c) - min(a,b,c))) < 1:
		if math.sqrt(a) + math.sqrt(b) >= math.sqrt(c):
			print("Yes")
		else:
			print("No")
	else:
		if round(math.sqrt(a) + math.sqrt(b)) < round(math.sqrt(c)):
			print("Yes")
		else:
			print("No")
