#
# 　　  ⋀_⋀　 

#　　  (･ω･)  
# .／ Ｕ ∽ Ｕ＼

#  │＊　合　＊│
#  │＊　格　＊│ 
#  │＊　祈　＊│ 
#  │＊　願　＊│ 
#  │＊　　　＊│ 
#      ￣

#
import sys

# ... 






def MI_(): return map(INT_,input().split())

# ... 























def main():
    H,W,K = MI()
    K-=1

    dp = [[ModInt(0)]*W for _ in range(H+1)]
    dp[0][0] = ModInt(1)

    max_bit = 1<<(W-1)
    for h in range(H):
        [MASK]
    print(dp[-1][K])


if __name__ == '__main__':
    main()