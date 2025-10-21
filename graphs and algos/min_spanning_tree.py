class DisjointSet:
	# time O(N), space O(N)
	def __init__(self, vertices):
		self.vertices = vertices
		self.parent = {}
		for v in vertices:
			self.parent[v] = v
		self.rank = dict.fromkeys(vertices, 0)
	
	# time O(1), space O(1)
	def find(self, item):
		if self.parent[item] == item:
			return item
		return self.find(self.parent[item])
		
	# time O(1), space O(1)
	def union(self, x, y):
		xroot = self.find(x)
		yroot = self.find(y)
		if self.rank[xroot] < self.rank[yroot]:
			self.parent[xroot] = yroot
		elif self.rank[xroot] > self.rank[yroot]:
			self.parent[yroot] = xroot
		else:
			self.parent[yroot] = xroot
			self.rank[xroot] += 1

# vertices = ["A", "B", "C", "D", "E"]

# ds = DisjointSet(vertices)
# ds.union("A", "B")
# print(ds.find("A"))


# we create a graph to show Kruskal algorithm, we will call it K graph
class KGraph:
	def __init__(self, vertices):
		self.vertices = vertices
		self.graph = []
		self.nodes = []
		self.MST = []
	
	def add_edge(self, src, dest, weight):
		self.graph.append([src, dest, weight])
	
	def add_node(self, value):
		self.nodes.append(value)
	
	def print_solution(self, src, dest, weight):
		for src, dest, weight in self.MST:
			print("%s - %s: %s" % (src, dest, weight))
	
	def kruskal_algorithm(self):
		i, e = 0, 0
		ds = DisjointSet(self.nodes)
		self.graph = sorted(self.graph, key=lambda item: item[2])
		while e < self.vertices - 1:
			s, d, w = self.graph[i]
			i += 1
			x = ds.find(s)
			y = ds.find(d)
			if x != y:
				e += 1
				self.MST.append([s, d, w])
				ds.union(x, y)

		self.print_solution(s, d, w)
	


g = KGraph(5)
g.add_node("A")
g.add_node("B")
g.add_node("C")
g.add_node("D")
g.add_node("E")
# This non directed, so we will go both ways
g.add_edge("A", "B", 5)
g.add_edge("A", "C", 13)
g.add_edge("A", "E", 15)
g.add_edge("B", "A", 5)
g.add_edge("B", "C", 10)
g.add_edge("B", "D", 8)
g.add_edge("C", "A", 13)
g.add_edge("C", "B", 10)
g.add_edge("C", "E", 20)
g.add_edge("C", "D", 6)
g.add_edge("D", "B", 8)
g.add_edge("D", "C", 6)
g.add_edge("E", "A", 15)
g.add_edge("E", "C", 20)

# g.kruskal_algorithm()


# we create a graph to show Prims algorithm, we will call it P graph
class PGraph:
	def __init__(self, vertex_num, edges, nodes):
		self.vertex_num = vertex_num
		self.edges = edges
		self.nodes = nodes
		self.MST = []

	def print_solution(self):
		print("Edge : Weight")
		for s, d, w in self.MST:
			print("%s -> %s: %s" % (s, d, w))

	# time O(V^3), space O(V)
	def prims_algorithm(self):
		visited = [0] * self.vertex_num
		edge_num = 0
		visited[0] = True
		while edge_num < self.vertex_num - 1:
			min = float("inf")
			for i in range(self.vertex_num):
				if visited[i]:
					for j in range(self.vertex_num):
						if not visited[j] and self.edges[i][j]:
							if min > self.edges[i][j]:
								min = self.edges[i][j]
								s = i
								d = j
			self.MST.append([self.nodes[s], self.nodes[d], self.edges[s][d]])
			visited[d] = True
			edge_num += 1
		self.print_solution()


edges = [[0, 10, 20, 0, 0],
		 [10, 0, 30, 5, 0],
		 [20, 30, 0, 15, 6],
		 [0, 5, 15, 0, 8],
		 [0, 0, 6, 8, 0]]
nodes = ["A", "B", "C", "D", "E"]
g = PGraph(5, edges, nodes)
g.prims_algorithm()
		

