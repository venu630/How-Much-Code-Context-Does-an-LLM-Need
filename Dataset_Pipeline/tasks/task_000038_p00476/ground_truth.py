        while H > 0:
            deficit = MAX_H - H
            if deficit != 0:
                heappush(pq, [-1 * min(MAX_H - H, wells[floor - 1]), wells[floor - 1], floor, H])
            c = costs[floor - 1]
            H -= c

            if floor >= N or H < 1:
                break
            floor += 1
