# ... 



def cmb(n, r):

    # ... 

    return result

# ... 






 
def main():
    #l,r,d=map(int,input().split())
    n=int(input())
    a=list(map(int,input().split()))
    now=1000
    nokoritemp=1000
    kabu=0
    bos=[0 for i in range(n)] #0=buy 1=sell 2=none
    for i in range(n-1):
        if a[i]>a[i+1]:
            bos[i]=1
    bos[n - 1] = 1
#    for i in range(n-1):
 #       if bos[i+1]==1 and bos[i]==1:
 #           bos[i]=2
 

    # ... 

    for i in range(n):
        if bos[i]==1:
            now=now+kabu*a[i]
            kabu=0
        [MASK]

    # ... 