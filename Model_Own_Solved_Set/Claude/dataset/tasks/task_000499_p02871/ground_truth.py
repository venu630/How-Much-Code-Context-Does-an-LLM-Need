	while len(unsearched_nodes)!=0: #未探索ノードがある限り繰り返す。
		for i in range(v+1): #distanceリストを作っていく。
			if chizukai[min_index][i]!=0:
				if distance[i]>distance[min_index]+chizukai[min_index][i]: #distanceリスト更新
					distance[i]=distance[min_index]+chizukai[min_index][i]
					previous_nodes[i]=min_index #previous_nodesも更新
		mini=float("inf") #最小値を探す。初期値はinf。
		for i in unsearched_nodes: #未探索ノードでforループ。最短距離の点を確定させていく。
			if mini>distance[i]:
				mini=distance[i] #未確定の中の最小値を探す。
				min_index=i #最小値のインデックスを保存。
		unsearched_nodes.remove(min_index) #確定したので消す。
		mae_index=min_index
