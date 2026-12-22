import collections

#リストの中のすべての和の組み合わせについて、合計値と組み合わせ数の辞書を返す
def dictKazu(lst):
    dc = collections.defaultdict(lambda: 0)
    for n in range(1, 2**len(lst)):
        wa = 0
        nbit = '0'*(len(lst)-len(bin(n))+2) + bin(n)[2:]

        for i, l in enumerate(nbit):
            if int(l) == 0:
                pass
            else:
                wa += lst[i]
        dc[wa] += 1
    return dc
       

#昇順にソートされたリストに対し、0が始まるインデックスと、正に切り替わるインデックスを返す
#0が存在しない場合は、[0]=-1を設定
def seifu_i(sortedlst):
    ans = []
    if sortedlst[0] > 0 or sortedlst[-1] < 0:
        return [-1, -1]
    else:
        #0が存在するケース
        if sortedlst.count(0) != 0:
            ans.append(sortedlst.index(0))
            if sortedlst[-1] != 0:
                c = ans[0]         
                while sortedlst[c] <= 0:
                    c += 1
                ans.append(c)
            else:
                ans.append(-2)
        #0が存在しないケースは、最初のインデックスを-1にする
        else:
            ans.append(-1)
            c = 0
            if sortedlst[-1] != 0:
                while sortedlst[c] <= 0:
                    c += 1
                ans.append(c)
            else:
                ans.append(-2)
        return ans

#正負両方があるソートされたリストについて、0を除いて正負でリストをスプリット       
def split(check, sortedlst):
    if check[0] == -1:
        return [sortedlst[:check[1]], sortedlst[check[1]:]]
    else:
        return [sortedlst[:check[0]], sortedlst[check[1]:]]

#組み合わせの数を確認
def tori(lst):
    sortedlst = sorted(lst)
    ch = seifu_i(sortedlst)
#    print("sorted ", sortedlst)
#    print("seifu_i ", ch)

    #組み合わせがないケース
    if ch == [-1, -1]:
        return 0

    #0のみの組み合わせしかありえないケース
    elif ch[0] == 0 or ch[1] == -2:
        if ch[1] == -2:
            zerokazu = len(sortedlst) - ch[0]
        else:
            zerokazu = ch[1] - ch[0]
        return 2**(zerokazu)-1

    #正負が両方あるケース    
    else:
        sp = split(ch, sortedlst)
        negls = [-i for i in sp[0]]
        posls = sp[1]
        negdict, posdict = dictKazu(negls), dictKazu(posls)
#        print("neg ", negdict)
#        print("pos ", posdict)
        if ch[0] == -1:
            zerokazu = 0
        else:
            zerokazu = ch[1] - ch[0]
        
        total = 0
        if len(negdict) > len(posdict):
            for i in negdict:
                if i in posdict:
#                    print("i in posdict ", i, posdict[i], negdict[i])
                    total += negdict[i] * posdict[i]
        else:
            for i in posdict:
                if i in negdict:
                    total += negdict[i] * posdict[i]
        if total == 0:
            if zerokazu == 0:
                return 0
            else:
                return 2**(zerokazu)-1
        else:
            if zerokazu == 0:
                return total
            else:
                return total*2**zerokazu + 2**(zerokazu)-1
         

             

N, A = [int(i) for i in input().split()]
x = [int(i) for i in input().split()]
xa = []
for i in range(N):
    xa.append(x[i] - A)

#print(xa)
#print(dictKazu(xa))
#print(seifu_i(xa))
print(tori(xa))
