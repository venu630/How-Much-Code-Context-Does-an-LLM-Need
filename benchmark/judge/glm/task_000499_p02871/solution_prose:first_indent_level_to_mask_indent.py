import math

[v,e]=list(map(int,input().split()))
chizu=[]
for i in range(e):
	chizu.append(list(map(int,input().split())))
tmax=int(input())
info=[]
for i in range(tmax):
	kari=[]
	nnew=int(input())
	kari.append(nnew)
	for j in range(nnew):
		kari.append(list(map(int,input().split())))
	info.append(kari)
#入力受け取り完了

chizukai=[[0 for i in range(v+1)]for j in range(v+1)]
for i in range(e):
	chizukai[chizu[i][0]][chizu[i][1]]=chizu[i][2]
	chizukai[chizu[i][1]][chizu[i][0]]=chizu[i][2]
#地図完成

#ダイクストラ法により、あるノードからあるノードへの最短ルートを求める。
def dijkstra(s,g,chizukai):
	import math
	distance=[float("inf") for i in range(v+1)] #スタートから各ノードへの最短距離のリスト。最初は全部infで定義。
	distance[s]=0 #スタート地点への距離は0。
	previous_nodes=[-1 for i in range(v+1)] #ひとつ前に到達するノードのリスト。
	previous_nodes[0]=float("inf") #ここは定義できないのでとりあえず無限大
	unsearched_nodes=list(range(1,v+1)) #未探索ノードの一覧。確定したのは消していく。
	unsearched_nodes.remove(s) #スタートは確定しているので除く。
	min_index=s #distanceリスト作るために初期値はスタートに設定。
	mae_index=s #最初に確定するノードの前に到達するノードはs。
	
import math

[v,e]=list(map(int,input().split()))
chizu=[]
for i in range(e):
    chizu.append(list(map(int,input().split())))
tmax=int(input())
info=[]
for i in range(tmax):
    kari=[]
    nnew=int(input())
    kari.append(nnew)
    for j in range(nnew):
        kari.append(list(map(int,input().split())))
    info.append(kari)
#入力受け取り完了

chizukai=[[0 for i in range(v+1)]for j in range(v+1)]
for i in range(e):
    chizukai[chizu[i][0]][chizu[i][1]]=chizu[i][2]
    chizukai[chizu[i][1]][chizu[i][0]]=chizu[i][2]
#地図完成

#ダイクストラ法により、あるノードからあるノードへの最短ルートを求める。
def dijkstra(s,g,chizukai):
    import math
    distance=[float("inf") for i in range(v+1)] #スタートから各ノードへの最短距離のリスト。最初は全部infで定義。
    distance[s]=0 #スタート地点への距離は0。
    previous_nodes=[-1 for i in range(v+1)] #ひとつ前に到達するノードのリスト。
    previous_nodes[0]=float("inf") #ここは定義できないのでとりあえず無限大
    unsearched_nodes=list(range(1,v+1)) #未探索ノードの一覧。確定したのは消していく。
    unsearched_nodes.remove(s) #スタートは確定しているので除く。
    min_index=s #distanceリスト作るために初期値はスタートに設定。
    mae_index=s #最初に確定するノードの前に到達するノードはs。
    
    while unsearched_nodes:
        #unsearched_nodesの中からdistanceが最小のノードを探す
        min_distance = float("inf")
        for node_index in unsearched_nodes:
            if distance[node_index] < min_distance:
                min_distance = distance[node_index]
                min_index = node_index
        
        if min_distance == float("inf"):
            break #これ以上探索するノードがない
        
        unsearched_nodes.remove(min_index) #探索したノードはリストから削除
        
        #min_indexから到達できるノードのdistanceを更新
        for node_index in range(1, v+1):
            if chizukai[min_index][node_index] > 0: #min_indexとnode_indexが繋がっているか
                new_distance = distance[min_index] + chizukai[min_index][node_index]
                if new_distance < distance[node_index]:
                    distance[node_index] = new_distance
                    previous_nodes[node_index] = min_index
    
    routelist=[g]
    ima=g
    while True:
        routelist.append(previous_nodes[ima])
        ima=previous_nodes[ima]
        if ima==s:
            break
    routelist.reverse() #道順完成
    kyorilist=[]
    for i in range(len(routelist)-1):
        kyorilist.append(chizukai[routelist[i]][routelist[i+1]])
    
    return [routelist,kyorilist] 
    
    
shirushi=0 #stayならば1にする
maenode=1 #前にいたノード
tuginode=-1 #次に行くノード
kyori=0 #前にいたノードからの距離
tansakuzumi=0 #ルート探索済みかどうか
nidai=[] #目的地に行くだけで配達が終了する配達先
jimusho=[] #一度事務所へ戻らないといけない配達先
sindo=1 #次に行くノードはルートリストのどこか
kikan=0 #帰還命令

for i in range(tmax):
    shirushi=0
    kikan=0
    #とりあえず荷物渡せるなら渡す
    if kyori==0: #もしノード上にいるなら荷台リストからそのノードは消す。
        for j in range(nidai.count(maenode)):
            nidai.remove(maenode)

    #では注文の処理
    if maenode==1 and kyori==0: #事務所にいるならば
        for j in range(len(jimusho)): #まず事務所リストを積む
            nidai.append(jimusho[j])
        jimusho.clear() #事務所リストは空に
        for j in range(info[i][0]): #そのとき注文入ったものも積む
            nidai.append(info[i][j+1][1])
    else: #事務所にいなければ
        for j in range(info[i][0]): #入った注文は事務所リストに
            jimusho.append(info[i][j+1][1])
    
    if len(jimusho)>=250 or len(nidai)<50:
        kikan=1
    
    #移動先を決める
    if tansakuzumi==0: #ルート探索する必要がある場合
        if len(nidai)!=0: #荷台に荷物があるならば
            if kikan==0: #帰還命令出ていなければ次へ
                [r,k]=dijkstra(maenode,nidai[0],chizukai)
                tuginode=r[sindo]
                tansakuzumi=1
            else: #帰還命令出ていれば帰還
                [r,k]=dijkstra(maenode,1,chizukai)
                tuginode=r[sindo]
                tansakuzumi=1
                if tuginode==1 and maenode==1:
                    shirushi=1
                    print(-1)
        else: #荷台が空っぽならば
            if maenode!=1: #事務所じゃないなら事務所に戻る
                [r,k]=dijkstra(maenode,1,chizukai)
                tuginode=r[sindo]
                tansakuzumi=1
            else: #事務所戻ったけど注文来てないなら待機
                print(-1)
                shirushi=1

    #出力    
    if shirushi==0:
        print(tuginode)
    
    #次に向けて移動
    if shirushi==0: #stayじゃないなら
        kyori+=1
        if kyori==k[sindo-1]: #その移動によりノードに到着するなら
            if tuginode==r[-1]: #そこが目的地ならば
                kyori=0
                maenode=tuginode
                tuginode=0 #つぎのノードはまだわからない
                tansakuzumi=0
                sindo=1
            else: #そこが通過するノードならば    
                kyori=0
                maenode=tuginode
                tuginode=r[sindo+1]
                sindo+=1
	
	routelist=[g]
	ima=g
	while True:
		routelist.append(previous_nodes[ima])
		ima=previous_nodes[ima]
		if ima==s:
			break
	routelist.reverse() #道順完成
	kyorilist=[]
	for i in range(len(routelist)-1):
		kyorilist.append(chizukai[routelist[i]][routelist[i+1]])
	
	return [routelist,kyorilist] 
	
	
shirushi=0 #stayならば1にする
maenode=1 #前にいたノード
tuginode=-1 #次に行くノード
kyori=0 #前にいたノードからの距離
tansakuzumi=0 #ルート探索済みかどうか
nidai=[] #目的地に行くだけで配達が終了する配達先
jimusho=[] #一度事務所へ戻らないといけない配達先
sindo=1 #次に行くノードはルートリストのどこか
kikan=0 #帰還命令

for i in range(tmax):
	shirushi=0
	kikan=0
	#とりあえず荷物渡せるなら渡す
	if kyori==0: #もしノード上にいるなら荷台リストからそのノードは消す。
		for j in range(nidai.count(maenode)):
			nidai.remove(maenode)

	#では注文の処理
	if maenode==1 and kyori==0: #事務所にいるならば
		for j in range(len(jimusho)): #まず事務所リストを積む
			nidai.append(jimusho[j])
		jimusho.clear() #事務所リストは空に
		for j in range(info[i][0]): #そのとき注文入ったものも積む
			nidai.append(info[i][j+1][1])
	else: #事務所にいなければ
		for j in range(info[i][0]): #入った注文は事務所リストに
			jimusho.append(info[i][j+1][1])
	
	if len(jimusho)>=250 or len(nidai)<50:
		kikan=1
	
	#移動先を決める
	if tansakuzumi==0: #ルート探索する必要がある場合
		if len(nidai)!=0: #荷台に荷物があるならば
			if kikan==0: #帰還命令出ていなければ次へ
				[r,k]=dijkstra(maenode,nidai[0],chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			else: #帰還命令出ていれば帰還
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
				if tuginode==1 and maenode==1:
					shirushi=1
					print(-1)
		else: #荷台が空っぽならば
			if maenode!=1: #事務所じゃないなら事務所に戻る
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			else: #事務所戻ったけど注文来てないなら待機
				print(-1)
				shirushi=1

	#出力	
	if shirushi==0:
		print(tuginode)
	
	#次に向けて移動
	if shirushi==0: #stayじゃないなら
		kyori+=1
		if kyori==k[sindo-1]: #その移動によりノードに到着するなら
			if tuginode==r[-1]: #そこが目的地ならば
				kyori=0
				maenode=tuginode
				tuginode=0 #つぎのノードはまだわからない
				tansakuzumi=0
				sindo=1
			else: #そこが通過するノードならば	
				kyori=0
				maenode=tuginode
				tuginode=r[sindo+1]
				sindo+=1

