# Binary Search Tree Node

from queue import SimpleQueue


class BSTNode:
	def __init__(self, value):
		self.left = None
		self.right = None
		self.value = value



#time O(logN), space O(logN)
def bst_insert(root, value):
	if root.value is None:
		root.value = value

	elif value <= root.value: # time O(N/2), space O(N/2)
		if root.left is None:
			root.left = BSTNode(value)
		else:
			bst_insert(root.left, value)
	else: # case when value > root.value, time O(N/2), space O(N/2)
		if root.right is None:
			root.right = BSTNode(value)
		else:
			bst_insert(root.right, value)

# time O(N), space O(N)
def preorder_traversal(root):
	'''
	root -> left -> right
	'''
	if not root: return

	print(root.value)
	preorder_traversal(root.left)
	preorder_traversal(root.right)

# time O(N), space O(N)
def inorder_travseral(root):
	'''
	left -> root -> right
	'''
	if not root: return

	inorder_travseral(root.left)
	print(root.value)
	inorder_travseral(root.right)

# time O(N), space O(N)
def postorder_traveral(root):
	'''
	left -> right -> root
	'''
	if not root: return

	postorder_traveral(root.left)
	postorder_traveral(root.right)
	print(root.value)

# time O(N), space O(N)
def levelorder_traversal(root):
	if not root: return

	queue = SimpleQueue()
	queue.put(root)

	while not queue.empty():
		root = queue.get()
		print(root.value)
		if root.left:
			queue.put(root.left)
		if root.right:
			queue.put(root.right)


# time O(logN), space O(logN)
def search_bst(root, value):
	if not root:
		return False

	if root.value == value:
		return True

	if value <= root.value:
		if root.left and value == root.left.value:
			return True
		else:
			return search_bst(root.left, value)
	else:
		if root.right and value == root.right.value:
			return True
		else:
			return search_bst(root.right, value)


def find_minimum(root):
	'''
	Finds the node with minimu value
	'''
	current = root
	while current.left:
		current = current.left
	return current


# time O(logN), space O(logN)
def delete_node(root, value):
	'''
	3 cases - 
	- A leaf node 
	- node has 2 children (find successor = min value from the right)
	- node has 1 child
	'''
	if root is None:
		return root
	
	if value <= root.value:
		root.left = delete_node(root.left, value)
	elif value > root.value:
		root.right = delete_node(root.right, value)
	else:
		if root.left is None:
			temp = root.right
			root = None
			return temp
		if root.right is None:
			temp = root.left
			root = None
			return temp
		
		temp = find_minimum(root.right)
		root.value = temp.value
		root.right = delete_node(root.right, temp.value)

	return root

# time O(1), space O(1)
def delete_bst(root):
	root.value = None
	root.left = None
	root.right = None

		
# bst = BSTNode(90)
# bst_insert(bst, 80)
# bst_insert(bst, 100)
# bst_insert(bst, 60)
# bst_insert(bst, 70)
# bst_insert(bst, 50)
# bst_insert(bst, 20)
# bst_insert(bst, 40)

# delete_node(bst, 90)
# print(levelorder_traversal(bst))



#Interview Questions:

# Given a sorted (increasing order) array with unique integer elements, write an algorithm to 
# create a binary search tree with minimal height.
# Example:
# sortedArray = [1,2,3,4,5,6,7,8,9]
# minimalTree(sortedArray)
# #Output
 
#    _5__  
#   /    \ 
#   3    8 
#  / \  / \
#  2 4  7 9
# /    /   
# 1    6 


class MyBSTNode:
	def __init__(self, value, left=None, right=None):
		self.left = left
		self.right = right
		self.value = value

def minimal_binary_tree(sorted_array):
	if len(sorted_array) == 0:
		return None
	if len(sorted_array) == 1:
		return MyBSTNode(sorted_array[0])
	mid = len(sorted_array) // 2
	left = minimal_binary_tree(sorted_array[:mid])
	right = minimal_binary_tree(sorted_array[mid+1:])
	return MyBSTNode(sorted_array[mid], left, right)


# Given a binary search tree, design an algorithm which creates a linked list of all the nodes 
# at each depth (i.e. if you have a tree with depth D, you’ll have D linked lists)

# List of Depth
class LinkedList:
    def __init__(self, val):
        self.val = val
        self.next = None
    
    def add(self, val):
        if self.next is None:
            self.next = LinkedList(val)
        else:
            self.next.add(val)
			
    def __str__(self):
        return "({val})".format(val = self.val) + str(self.next)

class BinaryTree:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
    
def depth(tree):
    if tree == None:
        return 0
    if tree.left == None  and tree.right == None:
        return 1
    else:
        depthLeft = 1 + depth(tree.left)
        depthRight = 1 + depth(tree.right)
        if depthLeft > depthRight:
            return depthLeft
        else:
            return depthRight

def treeToLinkedList(tree, custDict = {}, d = None):
    if d == None:
        d = depth(tree)
    if custDict.get(d) == None:
        custDict[d] = LinkedList(tree.val)
    else:
        custDict[d].add(tree.val)
        if d == 1:
            return custDict
    if tree.left != None:
        custDict = treeToLinkedList(tree.left, custDict, d-1)
    if tree.right != None:
        custDict = treeToLinkedList(tree.right, custDict, d-1)
    return custDict

mainTree = BinaryTree(1)
two = BinaryTree(2)
three = BinaryTree(3)
four = BinaryTree(4)
five = BinaryTree(5)
six = BinaryTree(6)
seven = BinaryTree(7)
mainTree.left = two
mainTree.right = three
two.left = four
two.right = five
three.left = six
three.right = seven

custDict = treeToLinkedList(mainTree)
print(custDict[3])
print(custDict[2])
print(custDict[1])
# for depthLevel, linkedList in custDict.items():
#     print("{0} {1}".format(depthLevel, linkedList))


# Implement a function to check if a binary tree is a Binary Search Tree.

class TreeNode:
     def __init__(self, value):
         self.val = value
         self.left = None
         self.right = None

def helper(node, minValue = float('-inf'), maxValue = float('inf')):
    if not node:
        return True
    val = node.val
    if val <= minValue or val >= maxValue:
        return False
    
    if not helper(node.right, val, maxValue):
        return False
    
    if not helper(node.left, minValue, val):
        return False
    
    return True

def isValidBST(root):
    return helper(root)

root1 = TreeNode(2)
root1.left = TreeNode(1)
root1.right = TreeNode(4)

# print(isValidBST(root1))

root2 = TreeNode(4)
root2.left = TreeNode(1)
root2.right = TreeNode(3)

# print(isValidBST(root2))


# In-order Successor in BST - LeetCode 285
# Write an algorithm to find the next node (i.e in-order successor) of given node in a binary search
# tree. You may assume that each node has a link to its parent.
class Node: 
	def __init__(self, key): 
		self.data = key 
		self.left = None
		self.right = None

def minValue(node):
    current = node
    while (current is not None):
        if current.left is None:
            break
        current = current.left
    return current

def inOrderSuccessor(root, n):
    if n.right is not None:
        return minValue(n.right)
    
    p = n.parent
    while p is not None:
        if n != p.right:
            break
        n = p
        p = p.parent
    return p 

def insert(node, data):
   if node is None:
       return Node(data)
   else:
       if data <= node.data:
           temp = insert(node.left, data)
           node.left = temp
           temp.parent = node
       else:
           temp = insert(node.right, data)
           node.right = temp
           temp.parent = node      
       return node

root = None
root = insert(root, 4)
root = insert(root, 2)
root = insert(root, 8)
root = insert(root, 1)
root = insert(root, 3)
root = insert(root, 5)
root = insert(root, 9)

temp = root.left #2

successor = inOrderSuccessor(root, temp)
print(successor.data)

if successor is not None:
    print("Inorder successor of %d is %d" %(temp.data, successor.data))
else:
    print("Inorder successor does not exist")



