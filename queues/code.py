from collections.abc import Iterable
from typing import Any, Optional


# Queue without size limit - with python lists
class Queue:
	def __init__(self, iterable: Optional[Iterable] = None):
		self._size = 0
		self.store = []

		if iterable:
			for x in iterable:
				self.enqueue(x)
	
	def __str__(self):
		return " ".join([str(x) for x in self.store])
	
	def __len__(self):
		return self._size

	def isempty(self):
		if self.store == []:
			return True
		return False
	
	def enqueue(self, value: Any):
		self.store.append(value)
		self._size += 1
	
	def dequeue(self):
		if self.isempty():
			raise Exception("Empty Queue")
		self._size -= 1
		return self.store.pop(0)
	
	def peek(self):
		if self.isempty():
			raise Exception("Empty Queue")
		return self.store[0]
	
	def delete(self):
		self.store.clear()
		self._size = 0


# Queue with a size limit - with python lists.
# It's called circular queues
class CircularQueue:

	def __init__(self, iterable: Optional[Iterable]=None, maxsize: int=10):
		self.maxsize = maxsize
		self.start = -1
		self.top = -1
		self._size = 0
		self.store = [None] * self.maxsize

		if iterable:
			for x in iterable:
				self.enqueue(x)
				
	def __str__(self):
		return " ".join([str(x) for x in self.store])
	
	def __len__(self):
		return self._size

	def isfull(self):
		if self.top + 1 == self.start:
			return True
		if self.start == 0 and self.top + 1 == self.maxsize:
			return True
		return False
	
	def isempty(self):
		if self.top == -1:
			return True
		return False

	def enqueue(self, value: Any):
		if self.isfull():
			raise Exception("Queue is full")
		
		if self.top + 1 == self.maxsize:
			self.top = 0
		else:
			self.top += 1
			if self.start == -1:
				self.start = 0
		self.store[self.top] = value
		self._size += 1
	
	def dequeue(self):
		if self.isempty():
			raise Exception("Queue is empty")
		
		elem = self.store[self.start]
		start = self.start 
		if self.start == self.top:
			self.start = -1
			self.top = -1
		elif self.start + 1 == self.maxsize:
			self.start = 0
		else:
			self.start += 1
		
		self.store[start] = None
		self._size -= 1
		return elem
	
	def peek(self):
		if self.isempty():
			raise Exception("Empty Queue")
		return self.store[self.start]
	
	def delete(self):
		self.store.clear()
		self.top = -1
		self.start = -1
		self._size = 0


# Queue in python - with linkedlist
class Node:
	def __init__(self, value: Any) -> None:
		self.next = None
		self.value = value
	
	def __str__(self) -> str:
		return str(self.value)

class LinkedList:
	def __init__(self) -> None:
		self.head = None
		self.tail = None
	
	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next

# Linkedlist queue
class LQueue:
	def __init__(self, iterable: Optional[Iterable] = None) -> None:
		self._size = 0
		self.linkedlist = LinkedList()

		if iterable:
			for x in iterable:
				self.enqueue(x)
	
	def __len__(self):
		return self._size

	def __str__(self):
		return " ".join([str(node.value) for node in self.linkedlist])
	
	def isempty(self):
		if self.linkedlist.head is None:
			return True
		return False

	def enqueue(self, value: Any):
		node = Node(value)
		if self.linkedlist.head is None:
			self.linkedlist.head = node
			self.linkedlist.tail = node
		else:
			self.linkedlist.tail.next = node
			self.linkedlist.tail = node
		self._size += 1
	
	def dequeue(self):
		if self.isempty():
			raise Exception("Queue is empty")
		
		elem = self.linkedlist.head.value
		if self.linkedlist.head == self.linkedlist.tail:
			self.linkedlist.head = None
			self.linkedlist.tail = None
		else:
			self.linkedlist.head = self.linkedlist.head.next
		self._size -= 1
		return elem
	
	def peek(self):
		if self.isempty():
			raise Exception("Queue is empty")
		
		return self.linkedlist.head.value
	
	def delete(self):
		self.linkedlist.head = None
		self.linkedlist.tail = None
	

## Python Standard Library Queue implementations
from collections import deque  # Both FIFO & LIFO (implemented using doubly linkedlist) 
import queue
# queue.Queue  # FIFO queque with maxsize
# queue.LifoQueue  # Stacks basically (LIFO)
# queue.SimpleQueue  # FIFO without maxsize
# queue.PriorityQueue   # Ordered queues
from multiprocessing import Queue



# print(qq.isfull())
# print(qq.isempty())

# qq.enqueue(1)
# qq.enqueue(2)
# qq.enqueue(3)
# print(qq)
# print(qq.dequeue())
# print(qq.peek())
# print(qq.peek())

# qq.dequeue()
# print(qq)















# from queue import Queue

# q = Queue()
