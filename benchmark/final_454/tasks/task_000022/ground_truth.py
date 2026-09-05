		if w == 2:
			a, sz = sz, sz+1
			tbl.append(po[0])
			b, sz = sz, sz+1
			tbl.append(po[1])
			pushBack(a, b)
			pushBack(b, a)
		else:			# k >= 3
			j = sz		# j as memo
			sz += w
			tbl.extend(po)
			a, c = w-1, 1
			for b in range(w):
				pushBack(j+b, j+a)
				pushBack(j+b, j+c)
				a, c = a+1, c+1
				if a == w: a = 0
				if c == w: c = 0
