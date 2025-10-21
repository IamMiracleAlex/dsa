from collections.abc import Iterable
from typing import Any, Optional

# Stack without size limit -- using python's list
class Stack:
	def __init__(self, iterable: Optional[Iterable] = None):
		self.store = []
		self._size = 0

		if iterable:
			for x in iterable:
				self.push(x)
	
	def __str__(self):
		return "\n".join([str(x) for x in reversed(self.store)])
	
	def __len__(self):
		return self._size
	
	def isempty(self):
		if self._size > 0:
			return False
		return True
	
	def push(self, value: Any):
		self._size += 1
		self.store.append(value)
	
	def pop(self):
		if self._size == 0:
			raise Exception("Stack is Empty")
		self._size -= 1
		return self.store.pop()
	
	def peep(self):
		if self._size == 0:
			raise Exception("Stack is Empty")
		return self.store[-1]
	
	def delete(self):
		self._size = 0
		self.store = []


# Stack with size limit (Limited Stack) - using python's list
class LStack:
	def __init__(self, iterable: Optional[Iterable] = None, limit: int = 10):
		self.store = []
		self._size = 0
		self._limit = limit

		if iterable:
			for x in iterable:
				self.push(x)

	def __str__(self):
		return "\n".join([str(x) for x in reversed(self.store)])
	
	def __len__(self):
		return self._size
	
	def isfull(self):
		if self._size == self._limit:
			return True
		return False
	
	def isempty(self):
		if self._size > 0:
			return False
		return True
	
	def push(self, value: Any):
		if self.isfull():
			raise Exception("Stack is full")
		self._size += 1
		self.store.append(value)
	
	def pop(self):
		if self._size == 0:
			raise Exception("Stack is Empty")
		self._size -= 1
		return self.store.pop()
	
	def peep(self):
		if self._size == 0:
			raise Exception("Stack is Empty")
		return self.store[-1]
	
	def delete(self):
		self._size = 0
		self.store = []


# Stack implementation with Linkedlist
class Node:
	def __init__(self, value: Any):
		self.next = None
		self.value = value

class LinkedList:
	def __init__(self):
		self.head = None

	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next 

# The linked list stack
class LLStack:
	def __init__(self):
		self.linkedlist = LinkedList()
		self._size = 0

	def __str__(self):
		return "\n".join([str(x.value) for x in self.linkedlist])
	
	def __len__(self):
		return self._size
	
	def isempty(self):
		if self.linkedlist.head is None:
			return True
		return False
	
	def push(self, value: Any):
		node = Node(value)
		node.next = self.linkedlist.head
		self.linkedlist.head = node
		self._size += 1

	def peep(self):
		if self.linkedlist.head is None:
			raise Exception("Linkedlist is empty")
		return self.linkedlist.head.value

	def pop(self):
		if self.linkedlist.head is None:
			raise Exception("Linkedlist is empty")

		popped = self.linkedlist.head.value
		new_head = self.linkedlist.head.next
		self.linkedlist.head = new_head
		self._size -= 1
		return popped
	
	def delete(self):
		self.linkedlist.head = None
		self._size = 0


# Interview questions.

# Imagine a (literal) stack of plates. If the stack gets too high, it might topple. Therefore, in
# real life, we would likely start a new stack when the previous stack exceeds some threshold.
# Implement a datastructure SetOfStacks that mimics this. SetOfStacks should be composed of several
# stacks and should create a new stack once the previous one exceeds capacity.
# SetOfStacks.push() and SetOfStacks.pop() should behave identically to a single stack (that is,
# pop() should return the same values as it would if there were just a single stack).
# the minimum element? Push, pop and min should all operate in O(1).

# Follow up:
# Implement a fucntion pop_at(int index) which performs a pop operation on a specific sub stack

class MultiStack:
	def __init__(self, capacity: int):
		# self.store = [[]] #[[], [], ...]
		# self.current = 0
		self.store = [] #[[], [], ...]
		self.capacity = capacity
		self.current = -1
	
	def __str__(self):
		return str(self.store)
	
	# def push(self, value):
	# 	len_curr_store = len(self.store[self.current])
	# 	if len_curr_store < self.capacity:
	# 		self.store[self.current].append(value)
	# 	else: # len_curr_store == self.capacity
	# 		self.store.append([value])
	# 		self.current += 1

	def push(self, value):
		if self.current == -1:
			self.store.append([value])
			self.current += 1
		elif len(self.store[self.current]) < self.capacity:
			self.store[self.current].append(value)
		else: # len_curr_store == self.capacity
			self.store.append([value])
			self.current += 1

	# def pop(self):
	# 	if len(self.store[self.current]) > 0:
	# 		popped = self.store[self.current].pop()
	# 		if len(self.store[self.current]) == 0:
	# 			self.store.pop(self.current)
	# 			self.current -= 1
	# 		return popped
	# 	raise Exception("Empty Stack")

	def pop(self):
		if self.current == -1:
			raise Exception("Empty Stack")

		if len(self.store[self.current]) > 0:
			popped = self.store[self.current].pop()
			if len(self.store[self.current]) == 0:
				self.store.pop(self.current)
				self.current -= 1
			return popped
		

	# def pop_at(self, index: int):
	# 	if index > len(self.store):
	# 		raise IndexError("Index error")
	# 	if len(self.store[index]) < 1:
	# 		raise Exception("Empty stack")

	# 	popped = self.store[index].pop()
	# 	if len(self.store[index]) == 0:
	# 		self.store.pop(index)
	# 		self.current = len(self.store) - 1
			
	# 	return popped

	def pop_at(self, index: int):
		if index > len(self.store):
			raise IndexError("Index error")
		if len(self.store) == 0:
			raise Exception("Empty stack")

		popped = self.store[index].pop()
		if len(self.store[index]) == 0:
			self.store.pop(index)
			self.current = len(self.store) - 1
			
		return popped
		




stack = MultiStack()
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)
stack.push(6)
# stack.push(7)
# stack.push(8)
# stack.push(9)
print(stack)
print(stack.pop_at(0))
print(stack.pop())
print(stack.pop())
print(stack.pop()) 
print(stack.pop()) 
print(stack)

# print(len(stack))