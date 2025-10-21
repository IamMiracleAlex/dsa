class Graph:
	def __init__(self, vertices):
		self.vertices = vertices
		self.graph = []
		self.nodes = []
	
	def add_edge(self, src, dest, weight):
		self.graph.append([src, dest, weight])
	
	def add_node(self, value):
		self.nodes.append(value)
	
	def print_solution(self, dist):
		print("Vertex Distance from source")
		for key, value in dist.items():
			print("  " + key, " :  ", value)

	# time O(VE), space O(V)
	def bellman_ford(self, src):
		dist = {i : float("inf") for i in self.nodes}
		dist[src] = 0

		for _ in range(self.vertices - 1):
			for src, dest, weight in self.graph:
				if dist[src] != float("inf") and dist[src] + weight < dist[dest]:
					dist[dest] = dist[src] + weight
		
		for src, dest, weight in self.graph:
			if dist[src] != float("inf") and dist[src] + weight < dist[dest]:
				print("Graph contains negative cycle")

		self.print_solution(dist)

g = Graph(5)
g.add_node("A")
g.add_node("B")
g.add_node("C")
g.add_node("D")
g.add_node("E")
g.add_edge("A", "C", 6)
g.add_edge("A", "D", 6)
g.add_edge("B", "A", 3)
g.add_edge("C", "D", 1)
g.add_edge("D", "C", 2)
g.add_edge("D", "B", 1)
g.add_edge("E", "B", 4)
g.add_edge("E", "D", 2)
g.bellman_ford("E")