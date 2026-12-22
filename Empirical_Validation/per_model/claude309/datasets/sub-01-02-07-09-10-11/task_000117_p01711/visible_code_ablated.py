sys.setrecursionlimit(10**7)
def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)
def main():
    rr= []
    tt= [
            [13,7,8,0,1,2,3],
            [7,13,0,1,9,3,4],
            [8,0,13,2,3,10,5],
            [0,1,2,3,4,5,6],
            [1,9,3,4,13,6,11],
            [2,3,10,5,6,13,12],
            [3,4,5,6,11,12,13]
    ]
    while True:
        s=S()
        if s == '#':
            
        fil= [int(c)for c in s]
        i2= [2**i for i in range(128)]
        f3= {}
        [MASK]
        for k in range(3**7):
            a= []
            kk=k
            for _ in range(7):
                a.append(k%3)
                k//=3
            if 2 not in a:
                
            a.reverse()
            ki=a.index(2)
            e=0
            y=0
            for i in range(7):
                e*=3
                y*=3
                if i == ki:
                    y+=1
                else:
                    e+=a[i]
                    y+=a[i]
            fe=f3[e]
            fy=f3[y]
            if fe == fy:
                f3[kk]=fe
            else:
                f3[kk]=2
        f=True
        for k in range(2**13):
            ba= [1if i2[i]&k else 0for i in range(13)]+ [2]
            ca= []
            for i in range(7):
                ti=tt[i]
                e=0
                for c in ti:
                    e*=3
                    e+=ba[c]
                ca.append(f3[e])
            y=0
            for c in ca:
                y*=3
                y+=c
            if ca[3] != f3[y]:
                f=False
                
        if f:
            rr.append('yes')
        else:
            rr.append('no')
    
print(main())