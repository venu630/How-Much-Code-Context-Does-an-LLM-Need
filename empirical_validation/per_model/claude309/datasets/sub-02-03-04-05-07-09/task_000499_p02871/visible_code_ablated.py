import math

input()
	chizu.append(list(map(int,input().split())))
input()
	kari=[]
	nnew=int(input())
	kari.append(nnew)
		kari.append(list(map(int,input().split())))
	info.append(kari)

	chizukai[chizu[i][0]][chizu[i][1]]=chizu[i][2]
	chizukai[chizu[i][1]][chizu[i][0]]=chizu[i][2]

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
		routelist.append(previous_nodes[ima])
		ima=previous_nodes[ima]
			
	routelist.reverse() 
	kyorilist=[]
		kyorilist.append(chizukai[routelist[i]][routelist[i+1]])
	
	  
	
	










	shirushi=0
	kikan=0
	
			nidai.remove(maenode)

	
		
			nidai.append(jimusho[j])
		jimusho.clear() 
		
			nidai.append(info[i][j+1][1])
	
		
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