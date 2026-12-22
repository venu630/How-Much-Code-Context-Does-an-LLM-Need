    for index in reversed(range(len(expanded))):
        if index == 0 and expanded[index] == group:
            otherGroupCount = len([i for i in expanded if i == expanded[len(expanded)-1]])
            if otherGroupCount > 1:
                expanded[len(expanded)-1] = group
                break
        elif expanded[index] == group:
            sameGroupCount += 1
        elif expanded[index] != group and sameGroupCount > 0:
            otherGroupCount = len([i for i in expanded if i == expanded[index]])
            if otherGroupCount > 1:
                expanded[index] = group
            break
