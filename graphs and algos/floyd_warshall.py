
INF = 9999

def print_solution(nV, distance):
	for i in range(nV):
		for j in range(nV):
			if distance[i][j] == INF:
				print("INF", end=" ")
			else:
				print(distance[i][j], end=" ")
		print(" ")

# time O(V^3), space O(V^2)
def floyd_warshall(nV, G):
	distance = G
	for k in range(nV):
		for i in range(nV):
			for j in range(nV):
				distance[i][j] = min(distance[i][j], distance[i][k] + distance[k][j])
	
	print_solution(nV, distance)

G = [[0, 8, INF, 1],
	 [INF, 0, 1, INF],
	 [4, INF, 0, INF],
	 [INF, 2, 9, 0]
	]

floyd_warshall(4, G)