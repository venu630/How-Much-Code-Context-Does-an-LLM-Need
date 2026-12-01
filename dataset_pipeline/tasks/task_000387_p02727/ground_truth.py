        elif tempmax==tempc:
            total += tempc
            nowc+=1
            if nowx>=x:
                nowy+=1
                heapq.heappush(p,tempp)
                heapq.heappush(q,tempq)
            elif nowy>=y:
                nowx+=1
                heapq.heappush(p,tempp)
                heapq.heappush(q,tempq)
            else:
                if tempp<=tempq:
                    nowy += 1
                    heapq.heappush(p, tempp)
                    heapq.heappush(q, tempq)
                else:
                    nowx += 1
                    heapq.heappush(p, tempp)
                    heapq.heappush(q, tempq)
