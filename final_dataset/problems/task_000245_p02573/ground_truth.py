            while len(stck)>0:
                now, way = stck.pop(0)
                
                

                for nex in conns[now]:
                    if nex not in seen:
                        ct+=1
                        seen.add(nex)
                        ans = max(ans, ct)
                        stck.append((nex,way+1))
