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
chizukai=[[0 for i in range(v+1)]for j in range(v+1)]
for i in range(e):
	chizukai[chizu[i][0]][chizu[i][1]]=chizu[i][2]
	chizukai[chizu[i][1]][chizu[i][0]]=chizu[i][2]
	distance=[float("inf")for i in range(v+1)]
	distance[s]=0
	previous_nodes=[-1for i in range(v+1)]
	previous_nodes[0]=float("inf")
	unsearched_nodes=list(range(1,v+1))
	unsearched_nodes.remove(s)
	min_index=s
	mae_index=s
	[MASK]
	routelist=[g]
	ima=g
	while True:
		routelist.append(previous_nodes[ima])
		ima=previous_nodes[ima]
			break
	routelist.reverse()
	kyorilist=[]
	for i in range(len(routelist)-1):
		kyorilist.append(chizukai[routelist[i]][routelist[i+1]])
	return [routelist,kyorilist]
shirushi=0 
maenode=1 
tuginode=-1 
kyori=0 
tansakuzumi=0 
nidai=[] 
jimusho=[] 
sindo=1 
kikan=0 
for i in range(tmax):
	shirushi=0
	kikan=0
	
		for j in range(nidai.count(maenode)):
			nidai.remove(maenode)
	
		for j in range(len(jimusho)): 
			nidai.append(jimusho[j])
		jimusho.clear()
		for j in range(info[i][0]): 
			nidai.append(info[i][j+1][1])
	
		for j in range(info[i][0]): 
			jimusho.append(info[i][j+1][1])
		kikan=1
	
		
			
				[r,k]=dijkstra(maenode,nidai[0],chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
					shirushi=1
					print(-1)
		
			
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			
				print(-1)
				shirushi=1
		print(tuginode)
	
		kyori+=1
		
			
				kyori=0
				maenode=tuginode
				tuginode=0
				tansakuzumi=0
				sindo=1
			
				kyori=0
				maenode=tuginode
				tuginode=r[sindo+1]
				sindo+=1