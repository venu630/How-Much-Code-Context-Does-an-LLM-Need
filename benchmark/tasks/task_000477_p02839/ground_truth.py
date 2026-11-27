    if i == 0 and j == 0:     
      dp[i][j][cur] = True
    else:
      if i != 0:
        for k in range(m):
          if dp[i-1][j][k] == True:
            dp[i][j][abs(k+cur)] = True
            dp[i][j][abs(k-cur)] = True
      if j != 0:
        for k in range(m):
          if dp[i][j-1][k] == True:
            dp[i][j][abs(k+cur)] = True
            dp[i][j][abs(k-cur)] = True
