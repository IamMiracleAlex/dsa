

class Graph:
	def __init__(self):
		self.gdict = {} # adjancency list
	
	def __str__(self) -> str:
		return str(self.gdict)
	
	def add_graph(self, data):
		self.gdict.update(data)

	def add_vertex(self, vertex):
		if not vertex in self.gdict:
			self.gdict[vertex] = []

	def add_egde(self, vertex1, vertex2):
		if vertex1 in self.gdict and vertex2 in self.gdict:
			self.gdict[vertex1].append(vertex2)
			self.gdict[vertex2].append(vertex1)
	
	def remove_edge(self, vertex1, vertex2):
		if vertex1 in self.gdict and vertex2 in self.gdict:
			try:
				self.gdict[vertex1].remove(vertex2)
				self.gdict[vertex2].remove(vertex1)
			except ValueError:
				pass
	
	def remove_vertex(self, vertex):
		if vertex in self.gdict:
			for edge in self.gdict[vertex]:
				self.gdict[edge].remove(vertex)
			
			del self.gdict[vertex]
	
	# time O(V+E), space O(V+E)
	def bfs(self, vertex):
		visited = [vertex]
		queue = [vertex] # Use list for queue here
		while queue:
			dequeued = queue.pop(0)
			print(dequeued)
			for adjacent_vertex in self.gdict[dequeued]:
				if not adjacent_vertex in visited:
					visited.append(adjacent_vertex)
					queue.append(adjacent_vertex)
	
	# time O(V+E), space O(V+E)
	def dfs(self, vertex):
		visited = [vertex]
		stack = [vertex] # Use list as a stack
		while stack: # time O(V)
			popped = stack.pop()
			print(popped)
			for adj_vertex in self.gdict[popped]: # time O(E)
				if not adj_vertex in visited:
					visited.append(adj_vertex)
					stack.append(adj_vertex)


# Topological graph
class TGraph:
	def __init__(self, num_of_vertices):
		from collections import defaultdict

		self.graph = defaultdict(list)
		self.num_of_vertices = num_of_vertices

	def add_single_edge(self, vertex, edge):
		self.graph[vertex].append(edge)
	
	# time O(E)
	def topological_sort_util(self, vertex, visited, stack):
		visited.append(vertex)

		for i in self.graph[vertex]:
			if not i in visited:
				self.topological_sort_util(i, visited, stack)
		
		stack.insert(0, vertex) #trying to simulate FILO
	
	# time O(E+V), space O(E+V)
	def topological_sort(self):
		visited = []
		stack = []

		for key in list(self.graph):
			if not key in visited:
				self.topological_sort_util(key, visited, stack)
		print(stack)



# Single Source Shortest Path Graph
class SSSPGraph:
	def __init__(self, gdict=None) -> None:
		if gdict is None:
			gdict = {}
		self.gdict = gdict
	
	# time O(E), space O(E)
	# it's O(E) coz we are only visiting connected vertices, unlike normal
	# graph situations where we visit all
	def bfs(self, start, end):
		queue = [] # using list for a queue here
		queue.append([start])

		while queue: # time O(V)
			path = queue.pop(0)
			node = path[-1]
			if node == end:
				return path
			for adjacent in self.gdict.get(node, []): # time O(E)
				new_path = list(path)
				new_path.append(adjacent)
				queue.append(new_path)


# gdict = {
# 	"a": ["b", "c"],
# 	"b": ["d", "g"],
# 	"c": ["d", "e"],
# 	"d": ["f"],
# 	"e": ["f"],
# 	"g": ["f",],
# 	# "d": ["b", "c"],
# }

# graph = SSSPGraph(gdict)
# print(graph.bfs("a", "f"))
# graph.add_vertex("a")
# graph.add_vertex("b")
# graph.add_vertex("c")
# graph.add_vertex("d")
# graph.add_single_edge("a", "c")
# graph.add_single_edge("c", "e")
# graph.add_single_edge("e", "h")
# graph.add_single_edge("e", "f")
# graph.add_single_edge("f", "g")
# graph.add_single_edge("b", "d")
# graph.add_single_edge("b", "c")
# graph.add_single_edge("d", "f")
# graph.topological_sort()
# graph.add_single_edge("e", "f")
# graph.single_edge("e", "f")
# graph.single_edge("e", "f")
# print(graph)
# graph.dfs("a")



#Interview Questions:


# Given a directed graph and two nodes (S and E), design an algorithm to find out whether 
# there is a route from S to E.
# Example:
# customDict = { "a" : ["c","d", "b"],
#             "b" : ["j"],
#             "c" : ["g"],
#             "d" : [],
#             "e" : ["f", "a"],
#             "f" : ["i"],
#             "g" : ["d", "h"],
#             "h" : [],
#             "i" : [],
#             "j" : []
#                }
 
# g = Graph(customDict)
# g.checkRoute("a", "j") #True

class DirectedGraph:
	def __init__(self, gdict=None) -> None:
		if gdict is None:
			gdict = {}
		self.gdict = gdict
	
	def add_edge(self, vertex, edge):
		self.gdict[vertex].append(edge)
	
	# Here we use bfs traversal method to search through
	# the graph, when we find the request node, we return True, else False
	def check_route(self, start_node, end_node):
		visited = [start_node]
		queue = [start_node] # Use list for queue here
		seen = False
		while queue:
			dequeued = queue.pop(0)
			for adjacent_vertex in self.gdict[dequeued]:
				if not adjacent_vertex in visited:
					if adjacent_vertex == end_node:
						seen = True
						break
					else:
						visited.append(adjacent_vertex)
						queue.append(adjacent_vertex)
		return seen


# Build Order
# You are given a list of projects and a list of dependencies (which is a list of pairs of projects,
#  where the second project is dependent on the first project). All of a project's dependencies must 
# be built before the project is. Find a build order that will allow the projects to be built. If there 
# is no valid build order, return an error.

def create_graph(projects, dependencies):
   project_graph = {}
   for project in projects:
       project_graph[project] = []
   for pairs in dependencies:
       project_graph[pairs[0]].extend(pairs[1])
   return project_graph
graph = create_graph(['A', 'B', 'C', 'D', 'E', 'F'], [('A','D'), ('F', 'B'), ('B','D'), ('F','A'), ('D','C')])
# print(graph)
 
def get_projects_with_dependencies(graph):
   projects_with_depen = set()
   for project in graph:
       # addin values from dictionaty because values are dependednt of key
       projects_with_depen = projects_with_depen.union(set(graph[project]))
   
   return projects_with_depen
 
dependents = get_projects_with_dependencies(graph)
# print(dependents)
 
def get_projects_wo_dependencies(projects_with, graph):
   projects_wo_dependencies = set()
   for project in graph:
       if not project in projects_with:
           projects_wo_dependencies.add(project)
   return projects_wo_dependencies
notDependents = get_projects_wo_dependencies(dependents, graph)
# print(notDependents)
 
def find_build_order(projects, dependencies):
   build_order = []
   project_graph = create_graph(projects, dependencies)
   while project_graph:
       print(project_graph)
       projects_with_depen = get_projects_with_dependencies(project_graph)
       projects_wo_depen = get_projects_wo_dependencies(projects_with_depen, project_graph)
       print(projects_wo_depen)
       if len(projects_wo_depen) == 0 and project_graph:
           raise ValueError('There is a cycle in the build order')
       for independent_project in projects_wo_depen:
           build_order.append(independent_project)
           del project_graph[independent_project]
   return build_order
 
# print(find_build_order(['A', 'B', 'C', 'D', 'E', 'F'], [('A','D'), ('F', 'B'), ('B','D'), ('F','A'), ('D','C')]))



# Design an algorithm and write code to find the first common ancestor of two nodes in a binary tree. 
# Avoid storing additional nodes in a data structure. NOTE: This is not necessarily a binary search 
# tree.

def first_common_ancestor(node1, node2):
  search1, search2 = node1, node2
  ancestors1, ancestors2 = [], []
  while search1 or search2:
    if search1:
      if search1 in ancestors2:
        return search1
      ancestors1.append(search1)
      search1 = search1.parent
      print(ancestors1)
    if search2:
      if search2 in ancestors1:
        return search2
      ancestors2.append(search2)
      search2 = search2.parent
      print(ancestors2)
  return None

class Node():
  def __init__(self, data=None, left=None, right=None):
    self.data, self.left, self.right = data, left, right
    self.parent = None
    if self.left:
      self.left.parent = self
    if self.right:
      self.right.parent = self

import unittest

class Test(unittest.TestCase):
  def test_first_common_ancestor(self):
    node1 = Node(11, Node(55), Node(77, Node(44)))
    node2 = Node(22, Node(99))
    self.assertEqual(first_common_ancestor(node1, node2), None)
    node3 = Node(33, node1, Node(88, Node(123, None, node2)))
    node4 = Node(44, node3, Node(66))
    self.assertEqual(first_common_ancestor(node1, node2), node3)

if __name__ == "__main__":
  unittest.main()