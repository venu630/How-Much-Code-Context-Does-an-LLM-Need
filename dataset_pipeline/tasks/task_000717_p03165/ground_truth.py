            if t[i-1]==s[j-1]:
                dp[i][j]=dp[i-1][j-1]+1
                arrow[i][j]="C"
            else:
                if dp[i][j-1]>dp[i-1][j]:
                    dp[i][j]=dp[i][j-1]
                    arrow[i][j]="L"
                else:
                    dp[i][j]=dp[i-1][j]
                    arrow[i][j]="U"
