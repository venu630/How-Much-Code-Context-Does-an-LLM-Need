            while h and s > 0:
                c = heapq.heappop(h)
                if c == 1:
                    ans +=1
                    s -= 1
                else:
                    if s >= c:
                        ans += s
                        s -= c
                    else:
                        ans += s
                        heapq.heappush(h, c-s)
                        s = 0
