	for s in T:
		tmp = ""
		if s == "r":
			tmp = "p"
		elif s == "s":
			tmp = "r"
		else:
			tmp = "s"
		TE[cnts].append(tmp)
		cnts += 1
		cnts %= K
