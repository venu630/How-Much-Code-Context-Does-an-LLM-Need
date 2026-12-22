    while True:
        if DivisionChecker(tempDivList) == True:
            CopiedList = copy.copy(tempDivList)
            retList.append(CopiedList)
        tempDivList = SwapEndOfDivList(tempDivList)
        if tempDivList == EndDivList:
            if DivisionChecker(tempDivList) == True:
                CopiedList = copy.copy(tempDivList)
                retList.append(CopiedList)
            break
