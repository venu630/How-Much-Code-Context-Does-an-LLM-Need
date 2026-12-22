        if cnt==m:
            test=que.top()
            if beam[i][0]<test:
                que.pop()
                que.push(beam[i][0])
                S+=beam[i][0]-test
        else:
            que.push(beam[i][0])
            S+=beam[i][0]
            cnt+=1
