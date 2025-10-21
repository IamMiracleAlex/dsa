# AVL Tree, an extension of BST

from queue import SimpleQueue

class AVLNode:
	def __init__(self, value):
		self.value = value
		self.right = None
		self.left = None
		self.height = 1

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


# time and space is O(1)
def get_height(root):
	if not root: 
		return 0
	return root.height

# time and space is O(1)
def right_rotation(disbalanced_node):
	new_root = disbalanced_node.left
	disbalanced_node.left = disbalanced_node.left.right
	new_root.right = disbalanced_node
	disbalanced_node.height = 1 + max(get_height(disbalanced_node.left), get_height(disbalanced_node.right))
	new_root.height = 1 + max(get_height(new_root.left), get_height(new_root.right))
	return new_root

# time and space is O(1)
def left_rotation(disbalanced_node):
	new_root = disbalanced_node.right
	disbalanced_node.right = disbalanced_node.right.left
	new_root.left = disbalanced_node
	disbalanced_node.height = 1 + max(get_height(disbalanced_node.left), get_height(disbalanced_node.right))
	new_root.height = 1 + max(get_height(new_root.left), get_height(new_root.right))
	return new_root

# time and space is O(1)
def get_balance(root):
	if not root:
		return 0
	return get_height(root.left) - get_height(root.right)


#time O(logN), space O(logN)
def insert_avl(root, value):
	if not root:
		return AVLNode(value)

	elif value < root.value: 
		root.left = insert_avl(root.left, value)
	else: 
		root.right = insert_avl(root.right, value)

	root.height = 1 + max(get_height(root.left), get_height(root.right))
	balance = get_balance(root)
	if balance > 1 and value < root.left.value:
		return right_rotation(root)
	
	if balance > 1 and value > root.left.value:
		root.left = left_rotation(root.left)
		return right_rotation(root)
	
	if balance < -1 and value > root.right.value:
		return left_rotation(root)
	
	if balance < -1 and value < root.right.value:
		root.right = right_rotation(root.right)
		return left_rotation(root)

	return root

def get_minimum(root):
	if root is None or root.left is None:
		return root
	return get_minimum(root.left)


# time O(logN), space O(logN)
def delete_node(root, value):
	if not root:
		return root
	
	if value < root.value:
		root.left = delete_node(root.left, value)
	elif value > root.value:
		root.right = delete_node(root.right, value)
	else:
		if root.left is None:
			temp = root.right
			root = None
			return temp
		elif root.right is None:
			temp = root.left
			root = None
			return temp
		temp = get_minimum(root.right)
		root.value = temp.value
		root.right = delete_node(root.right, temp.value)

	balance = get_balance(root)
	if balance > 1 and get_balance(root.left) >= 0: #LL
		return right_rotation(root)
	
	if balance > 1 and get_balance(root.left) < 0:
		root.left = left_rotation(root.left)
		return right_rotation(root)
	
	if balance < -1 and get_balance(root.right) <= 0: #RR
		return left_rotation(root)
	
	if balance < -1 and get_balance(root.right) > 0:
		root.right = right_rotation(root.right)
		return left_rotation(root)

	return root

def delete_avl(root):
	root.right = None
	root.left = None
	root.value = None


# avl = AVLNode(5)
# insert_avl(avl, 10)
# # insert_avl(avl, 15)
# delete_node(avl, 10)
# # insert_avl(avl, 20)
# levelorder_traversal(avl)



# Check Balanced - LeetCode 110
# Implement a function to check if a binary tree is balanced. For the purposes of this question,
#  a balanced tree is defined to be a tree such that the heights of the two subtrees of any node 
# never differ by more than one.

def isBalancedHelper(root):
    if root is None:
        return 0
    leftHeight = isBalancedHelper(root.left)
    if leftHeight == -1:
        return -1
    rightHeight = isBalancedHelper(root.right)
    if rightHeight == -1:
        return -1
    if abs(leftHeight-rightHeight)>1:
        return -1
    
    return max(leftHeight, rightHeight) + 1

def isBalanced(root):
    return isBalancedHelper(root) > -1

class Node():
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

N1 = Node("N1")
N2 = Node("N2")
N3 = Node("N3")
N4 = Node("N4")
N5 = Node("N5")
N6 = Node("N6")
N1.left = N2
N1.right = N3
N2.left = N4
N2.right = N5
N3.right = N6

# print(isBalanced(N1))