				if c.move > a.move + 1:
					if c.kind == OPEN:
						c.kind = CLOSE
						c = State(b, x, a, a.move + 1, a.dir)
						table[key] = c
					else:
						c.prev = a
						c.cost = c.cost - c.move + a.move + 1
						c.move = a.move + 1
						c.kind = OPEN
					heapq.heappush(q,c)
