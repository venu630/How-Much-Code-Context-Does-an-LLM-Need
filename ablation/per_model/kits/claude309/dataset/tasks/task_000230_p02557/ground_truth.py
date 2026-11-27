        if x == AS[i]:
            # use another number
            cy, y = heappop(queue)
            ret.append(y)
            bcount[y] -= 1
            if bcount[y]:
                heappush(queue, (cy + 1, y))
            heappush(queue, (cx, x))
        else:
            ret.append(x)
            bcount[x] -= 1
            if bcount[x]:
                heappush(queue, (cx + 1, x))
