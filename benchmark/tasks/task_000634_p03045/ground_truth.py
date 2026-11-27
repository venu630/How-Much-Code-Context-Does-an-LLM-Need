        while True:
            if len(stack)==0:
                break
            s=stack.pop()
            if visited[s]==0:
                stack.append(s)

                visited[s]=1
                c+=1
            if len(stack)==0:
                break
