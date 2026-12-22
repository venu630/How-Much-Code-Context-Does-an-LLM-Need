            if i==0:
                if check:
                    val,id1,id2=heapq.heappop(que)
                    while (id1,id2) in ban:
                        val,id1,id2=heapq.heappop(que)
                    if val>=-n:
                        return temp[i]+1
                heapq.heappush(que,(-temp[i]-temp[-i-1],i,N-i-1))
                ban.add((i+1,N-1-i))
            else:
                val,id1,id2=heapq.heappop(que)
                while (id1,id2) in ban:
                    val,id1,id2=heapq.heappop(que)
                if val>=-n:
                    return temp[i]+1
                heapq.heappush(que,(-temp[i]-temp[-i-1],i,N-1-i))
                ban.add((i+1,N-1-i))
