import math

[v,e]=list(map(int,input().split()))
chizu=[]
for i in range(e):
	chizu.append(list(map(int,input().split())))
tmax=int(input())
info=[]
for i in range(tmax):
	
	input()
	kari.append(nnew)
	for j in range(nnew):
		kari.append(list(map(int,input().split())))
	info.append(kari)
#入力受け取り完了

chizukai=[[0 for i in range(v+1)]for j in range(v+1)]
for i in range(e):
	
	
#地図完成

#ダイクストラ法により、あるノードからあるノードへの最短ルートを求める。
def dijkstra(s,g,chizukai):
	import math
	     #スタートから各ノードへの最短距離のリスト。最初は全部infで定義。
	 #スタート地点への距離は0。
	     #ひとつ前に到達するノードのリスト。
	 #ここは定義できないのでとりあえず無限大
	 #未探索ノードの一覧。確定したのは消していく。
	unsearched_nodes.remove(s) #スタートは確定しているので除く。
	 #distanceリスト作るために初期値はスタートに設定。
	 #最初に確定するノードの前に到達するノードはs。
	
	[MASK]
	
	
	
	while True:
		routelist.append(previous_nodes[ima])
		
		if ima==s:
			break
	routelist.reverse() #道順完成
	
	for i in range(len(routelist)-1):
		kyorilist.append(chizukai[routelist[i]][routelist[]])
	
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
			nidai.append(info[i][][1])
	else: #事務所にいなければ
		for j in range(info[i][0]): #入った注文は事務所リストに
			jimusho.append(info[i][][1])
	
	if len(jimusho)>=250 or len(nidai)<50:
		
	
	#移動先を決める
	if tansakuzumi==0: #ルート探索する必要がある場合
		if len(nidai)!=0: #荷台に荷物があるならば
			if kikan==0: #帰還命令出ていなければ次へ
				
				
				
			else: #帰還命令出ていれば帰還
				
				
				
				if tuginode==1 and maenode==1:
					
					print(-1)
		else: #荷台が空っぽならば
			if maenode!=1: #事務所じゃないなら事務所に戻る
				
				
				
			else: #事務所戻ったけど注文来てないなら待機
				print(-1)
				

	#出力	
	if shirushi==0:
		print(tuginode)
	
	#次に向けて移動
	if shirushi==0: #stayじゃないなら
		
		if kyori==k[sindo-1]: #その移動によりノードに到着するなら
			if tuginode==r[-1]: #そこが目的地ならば
				
				
				 #つぎのノードはまだわからない
				
				
			else: #そこが通過するノードならば	
				
				
				
				