class Heap:
	def __init__(self, maxsize):
		self.store = (maxsize + 1) * [None]
		self.heap_size = 0
		self.maxsize = maxsize + 1
	
	# time O(N), space O(1)
	def __iter__(self): # magic method for level order traversal
		for n in self.store[1:]:
			yield n

	# time O(1), space O(1)
	def peek(self):
		return self.store[1] 
	
	# time O(1), space O(1)
	def size(self):
		return self.heap_size

def heapify_insert(root, index, heap_type):
	parent_index = index // 2
	if index <= 1:
		return
	if heap_type == "min":
		if root.store[index] < root.store[parent_index]:
			temp = root.store[index]
			root.store[index] = root.store[parent_index]
			root.store[parent_index] = temp
		heapify_insert(root, parent_index, heap_type)
	elif heap_type == 'max':
		if root.store[index] > root.store[parent_index]:
			temp = root.store[index]
			root.store[index] = root.store[parent_index]
			root.store[parent_index] = temp
		heapify_insert(root, parent_index, heap_type)

# time O(logN), space O(logN)
def insert_node(root, value, heap_type):
	if root.heap_size + 1 == root.maxsize:
		return "Heap full"
	root.store[root.heap_size + 1] = value
	root.heap_size += 1
	heapify_insert(root, root.heap_size, heap_type)

def heapify_extract(root, index, heap_type):
	left_index = index * 2
	right_index = 2 * index + 1
	swap_child = 0

	if root.heap_size < left_index:
		return
	elif root.heap_size == left_index:
		if heap_type == "min":
			if root.store[index] > root.store[left_index]:
				temp = root.store[index]
				root.store[index] = root.store[left_index]
				root.store[left_index] = temp
		else:
			if root.store[index] < root.store[left_index]:
				temp = root.store[index]
				root.store[index] = root.store[left_index]
				root.store[left_index] = temp
	else:
		if heap_type == "min":
			if root.store[left_index] < root.store[right_index]:
				swap_child = left_index
			else:
				swap_child = right_index
			if root.store[index] > root.store[swap_child]:
				temp = root.store[index]
				root.store[index] = root.store[swap_child]
				root.store[swap_child] = temp
		else:
			if root.store[left_index] > root.store[right_index]:
				swap_child = left_index
			else:
				swap_child = right_index
			if root.store[index] < root.store[swap_child]:
				temp = root.store[index]
				root.store[index] = root.store[swap_child]
				root.store[swap_child] = temp
	heapify_extract(root, swap_child, heap_type)

# time O(logN), space O(logN)
def heap_extract(root, heap_type):
	if root.heap_size == 0:
		return
	extracted_node = root.store[1]
	root.store[1] = root.store[root.heap_size]
	root.store[root.heap_size] = None
	root.heap_size -= 1
	heapify_extract(root, 1, heap_type)
	return extracted_node

# time O(1), space O(1)
def delete_heap(root):
	root.store.clear()
	root.heap_size = 0
# heap = Heap(5)
# insert_node(heap, 4, "max")
# insert_node(heap, 5, "max")
# insert_node(heap, 2, "max")
# insert_node(heap, 1, "max")
# heap_extract(heap, "max")
# for x in heap:
# 	print(x)
