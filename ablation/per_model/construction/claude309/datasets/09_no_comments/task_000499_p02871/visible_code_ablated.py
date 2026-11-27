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

chizukai=[[0 for i in range(v+1)]for j in range(v+1)]
for i in range(e):
	chizukai[chizu[i][0]][chizu[i][1]]=chizu[i][2]
	chizukai[chizu[i][1]][chizu[i][0]]=chizu[i][2]

def dijkstra(s,g,chizukai):
	import math
	distance=[float("inf") for i in range(v+1)] 
	distance[s]=0 
	previous_nodes=[-1 for i in range(v+1)] 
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
		if ima==s:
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
	if kyori==0: 
		for j in range(nidai.count(maenode)):
			nidai.remove(maenode)

	if maenode==1 and kyori==0: 
		for j in range(len(jimusho)): 
			nidai.append(jimusho[j])
		jimusho.clear() 
		for j in range(info[i][0]): 
			nidai.append(info[i][j+1][1])
	else: 
		for j in range(info[i][0]): 
			jimusho.append(info[i][j+1][1])
	
	if len(jimusho)>=250 or len(nidai)<50:
		kikan=1
	
	if tansakuzumi==0: 
		if len(nidai)!=0: 
			if kikan==0: 
				[r,k]=dijkstra(maenode,nidai[0],chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			else: 
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
				if tuginode==1 and maenode==1:
					shirushi=1
					print(-1)
		else: 
			if maenode!=1: 
				[r,k]=dijkstra(maenode,1,chizukai)
				tuginode=r[sindo]
				tansakuzumi=1
			else: 
				print(-1)
				shirushi=1

	if shirushi==0:
		print(tuginode)
	
	if shirushi==0: 
		kyori+=1
		if kyori==k[sindo-1]: 
			if tuginode==r[-1]: 
				kyori=0
				maenode=tuginode
				tuginode=0 
				tansakuzumi=0
				sindo=1
			else: 
				kyori=0
				maenode=tuginode
				tuginode=r[sindo+1]
				sindo+=1