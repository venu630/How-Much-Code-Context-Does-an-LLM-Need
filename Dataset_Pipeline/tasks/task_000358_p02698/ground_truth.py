        if not visited[start]:

            tree.update(a[start],True,1+tree.query(a[start]))
            dp[start]=tree.query(n+1)
            b+=[a[start]]
            # print(start,b,dp[start])

            visited[start] = True
            for child in graph[start]:
                if not visited[child]:
                    stack.append(child)

        else:
            stack.pop()
            b.pop()
            #pop start.
            tree.update(a[start],False,0)
            finished[start] = True
