# Dijkstra Algorithm

class Edge:
	def __init__(self, weight, start_vertex, target_vertex):
		self.weight = weight
		self.start_vertex = start_vertex
		self.target_vertex = target_vertex

class Node:
	def __init__(self, name):
		self.name = name
		self.visited = False
		self.predecessor = None # previous node that led to this
		self.neighbors = []
		self.min_distance = float("inf")
	
	def __lt__(self, other_node):
		return self.min_distance < other_node.min_distance
	
	def add_edge(self, weight, dest_vertex):
		edge = Edge(weight, self, dest_vertex)
		self.neighbors.append(edge)

import heapq  # using builtin heap implementation

class Dijkstra:
	def __init__(self):
		self.heap = [] # heap list
	
	def calculate(self, start_vertex):
		start_vertex.min_distance = 0
		heapq.heappush(self.heap, start_vertex)

		while self.heap:
			#pop element with the lowest distance
			actual_vertex = heapq.heappop(self.heap)
			if actual_vertex.visited:
				continue
			
			# consider the neighbours
			for edge in actual_vertex.neighbors:
				start = edge.start_vertex
				target = edge.target_vertex
				new_distance = start.min_distance + edge.weight
				if new_distance < target.min_distance:
					target.min_distance = new_distance
					target.predecessor = start
					# update the heap
					heapq.heappush(self.heap, target)
			actual_vertex.visited = True

	def get_shortest_path(self, dest_vertex):
		print("The shorted path to the vertex is: {}".format(dest_vertex.min_distance))
		actual_vertex = dest_vertex
		while actual_vertex:
			print(actual_vertex.name, end=" ")
			actual_vertex = actual_vertex.predecessor

# Testing 
# 1. Create nodes
nodeA = Node("A")
nodeB = Node("B")
nodeC = Node("C")
nodeD = Node("D")
nodeE = Node("E")
nodeF = Node("F")
nodeG = Node("G")
nodeH = Node("H")

#2. Add edges
nodeA.add_edge(6, nodeB)
nodeA.add_edge(10, nodeC)
nodeA.add_edge(9, nodeD)

nodeB.add_edge(5, nodeD)
nodeB.add_edge(16, nodeE)
nodeB.add_edge(13, nodeF)

nodeC.add_edge(6, nodeD)
nodeC.add_edge(5, nodeH)
nodeC.add_edge(21, nodeG)

nodeD.add_edge(8, nodeF)
nodeD.add_edge(7, nodeH)

nodeE.add_edge(10, nodeG)

nodeF.add_edge(4, nodeE)
nodeF.add_edge(12, nodeG)

nodeH.add_edge(2, nodeF)
nodeH.add_edge(14, nodeG)

# 3. Call the algorithm

algorithm = Dijkstra()
algorithm.calculate(nodeA)
algorithm.get_shortest_path(nodeG)