	if kai(S) == True:
		tmp = len(S)
		tmp = (tmp -1) // 2
		if kai(S[:tmp]) == True:
			tmp = len(S)
			tmp = (tmp +3) // 2
			#print(S[tmp-1:])
			if kai(S[tmp-1:]) == True:

				print("Yes")
				sys.exit()
