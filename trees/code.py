# Tree with Linkedlists

from queue import SimpleQueue
from typing import Any


class TreeNode:
	def __init__(self, value):
		self.value = value
		self.left = None
		self.right = None

tree = TreeNode("drinks")
left = TreeNode("cold")
right = TreeNode("hot")
tree.left = left
tree.right = right

# Tree Traversal Methods

def preorder_traversal(root):
	'''
	root -> left -> right
	'''
	if not root:
		return
	print(root.value)
	preorder_traversal(root.left)
	preorder_traversal(root.right)

# preorder_traversal(tree)

def inorder_traversal(root):
	'''
	left -> root -> right
	'''
	if not root:
		return
	
	inorder_traversal(root.left)
	print(root.value)
	inorder_traversal(root.right)

# inorder_traversal(tree)

def postorder_traversal(root):
	'''
	left -> right -> root
	'''
	if not root: return

	postorder_traversal(root.left)
	postorder_traversal(root.right)
	print(root.value)

def levelorder_traversal(root): # N(O)
	'''
	Traverses all levels
		 '
	   '   '
	  ' '  '  '
	'''

	if not root: return

	queue = SimpleQueue()
	
	queue.put(root)
	while not queue.empty():
		root = queue.get()
		print(root.value)
		if root.left is not None:
			queue.put(root.left)
		if root.right is not None:
			queue.put(root.right)

# levelorder_traversal(tree)
# print("Hi")

## Binary Tree Search Using Level order traversal (since these uses queue and
#  others stacks(recursion))
def binary_tree_search(root, value): # O(N)
	if not root: return False

	queue = SimpleQueue()
	
	queue.put(root)
	while not queue.empty():
		root = queue.get()
		if root.value == value:
			return True

		if root.left is not None:
			queue.put(root.left)
		if root.right is not None:
			queue.put(root.right)
	return False

# print(binary_tree_search(tree, "cold"))

## Insert Method
## O(N) for time and space.
def binary_tree_insert(root, node):
	if not root: root = node

	queue = SimpleQueue()
	queue.put(root)
	while not queue.empty():
		root = queue.get()

		if root.left:
			queue.put(root.left)
		else:
			root.left = node

		if root.right:
			queue.put(root.right)
		else:
			root.right = node

new = TreeNode("juice")
binary_tree_insert(tree, new)
# print(levelorder_traversal(tree))


## Delete Binary Tree

# Helper methods
def get_deepest_node(root): # O(N)
	if not root: return

	queue = SimpleQueue()
	queue.put(root)
	while not queue.empty():
		root = queue.get()
		if root.left:
			queue.put(root.left)
		if root.right:
			queue.put(root.right)
	return root

def delete_deepest_node(root, deepest_node):
	if not root: return

	queue = SimpleQueue()
	queue.put(root)
	while not queue.empty():
		root = queue.get()
		if root is deepest_node:
			root.value = None
			return

		if root.right:
			if root.right is deepest_node:
				root.right.value = None
				return
			else:
				queue.put(root.right)

		if root.left:
			if root.left is deepest_node:
				root.left.value = None
				return
			else:
				queue.put(root.left)

# Both time and space complexity is O(N)
def delete_bt_node(root, node_val_to_delete):
	if not root: return

	queue = SimpleQueue()
	queue.put(root)

	while not queue.empty():
		root = queue.get()
		if root.value == node_val_to_delete:
			deepest_node = get_deepest_node(root)
			root.value = deepest_node.value
			delete_deepest_node(root, deepest_node)
		
		if root.left:
			queue.put(root.left)
		
		if root.right:
			queue.put(root.right)

# delete_bt_node(tree, "cold")

# O(1) for time and space complexity
def delete_binary_tree(root): 
	root.value = None
	root.left = None
	root.right = None

# delete_binary_tree(tree)



# Trees with Python Lists
class BinaryTree:
	def __init__(self, maxsize: int):
		self.maxsize = maxsize
		self.last_index = 0
		self.store = maxsize * [None] 
	
	# O (1)
	def insert(self, value: Any):
		if self.last_index + 1 == self.maxsize:
			return "Tree full"
		
		self.store[self.last_index + 1] = value
		self.last_index += 1
	
	# O (N)
	def __contains__(self, value: Any): 
		for v in self.store:
			if v == value:
				return True
		return False
	
	# O(N) / 2 == O(N), space O(N)
	def preorder_traversal(self, index=1):
		'''
		root -> left -> right
		'''
		if index > self.last_index:
			return
		
		print(self.store[index])
		self.preorder_traversal(index * 2)
		self.preorder_traversal(2*index + 1)
	
	# O(N) / 2 == O(N), space O(N)
	def inorder_traversal(self, index=1):
		'''
		left -> root -> right
		'''
		if index > self.last_index:
			return
		
		self.inorder_traversal(index * 2)
		print(self.store[index])
		self.inorder_traversal(2 * index + 1)
	
	# O(N) / 2 == O(N), space O(N)
	def postorder_traversal(self, index=1):
		'''
		left -> right -> root
		'''
		if index > self.last_index:
			return	

		self.postorder_traversal(index * 2)
		self.postorder_traversal(2 * index + 1)
		print(self.store[index])
	
	# time O(N), space O(1)
	def levelorder_traversal(self, index=1):
		'''
		Traverses all levels
			  '
			'   '
		  ' '  '  '
		'''
		for x  in self.store[index: self.last_index + 1]:
			print(x)
	
	# time O(N), space O(1)
	def delete_node(self, value):
		if self.last_index == 0:
			return "Empty Tree"

		for i in range(1, self.last_index + 1):
			if self.store[i] == value:
				self.store[i] = self.store[self.last_index]
				self.store[self.last_index] = None
				self.last_index -= 1
	
	# time O(1), space O(1)
	def delete_tree(self):
		self.store.clear()
		self.last_index = 0

root = BinaryTree(8)
root.insert("drinks")
root.insert("cold")
root.insert("hot")
root.insert("juice")

root.levelorder_traversal()
# print("juice" in root)