from collections.abc import Iterable
from typing import Any, Optional
import random

# Simple singly linked list
class SNode:
	def __init__(self, value: Any):
		self.value = value
		self.next = None
	
	def __str__(self):
		return "Node | {}".format(self.value)

	def __repr__(self):
		return self.__str__()

class SLinkedList:
	'''Singly Linkedlist. Argument must be an iterable if specified'''

	def __init__(self, iterable: Optional[Iterable] = None):
		self.head = None
		self.tail = None
		self._size = 0

		if iterable:
			for x in iterable:
				self.append(x)

	def __str__(self):
		return "<SLinkedList: Head | {}>".format(self.head)

	# traverse magic method, # O(N)
	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next
	
	# search magic method, # O(N)
	def __contains__(self, value: Any):
		for node in self:
			if node.value == value:
				return True
		return False

	def __len__(self): # O(1)
		return self._size

	# insert method, # O(N)
	def insert(self, value: Any, location: int):  
		new_node: SNode = SNode(value)

		# case when head is null, or location is at the end 
		if self.head is None or location == -1:
			self.append(value)

		elif location == 0: # at the beginning
			new_node.next = self.head
			self.head = new_node
			
		# Case when position doesn't make sense, just append
		elif location >= self._size - 1: 
			self.append(value)

		else:
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			
			next_node = temp_node.next
			temp_node.next = new_node
			new_node.next = next_node

			if temp_node == self.tail:
				self.tail = new_node

		self._size += 1
		
	def delete(self, location: int):
		if self.head is None:  # no elements
			raise Exception("Empty Linked list")

		elif location == 0: # deleting head
			if self.head == self.tail: # when there's just one element
				self.head = None
				self.tail = None
			else:
				self.head = self.head.next # multiple element

		elif location == -1: # deleting last element
			if self.head == self.tail:
				self.head = None
				self.tail = None
			else:
				node = self.head
				while node:
					if node.next == self.tail:
						break
					node = node.next
				node.next = None
				self.tail = node

		else: # deleting node from any giving location
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			next_node = temp_node.next
			temp_node.next = next_node.next
		self._size -= 1

	def clear(self):
		self.head = None
		self.tail = None
		self._size = 0
	
	def append(self, value: Any):
		new_node = SNode(value)
		if self.head is None:
			self.head = new_node
			self.tail = new_node

		else: # at the end
			self.tail.next = new_node
			self.tail = new_node
		self._size += 1

	def get(self, location: int, default: Any = None):
		if self.head is None:
			raise Exception("Empty Linked list")

		if location == -1:
			return self.tail.value
		
		index = 0
		for node in self:
			if index == location:
				return node.value
			index += 1
		return default

	def count(self, value: Any):
		count = 0
		for node in self:
			if node.value == value:
				count += 1
		return count


# Circular Singly Linkedlist. (We use same node as Singly linked list)
class CSLinkedList:
	'''Circular Singly Linkedlist. Argument must be an iterable if specified'''

	def __init__(self, iterable: Optional[Iterable] = None):
		self.head = None
		self.tail = None
		self._size = 0

		if iterable:
			for x in iterable:
				self.append(x)

	def __str__(self):
		return "<Circular SLinkedList: Head | {}>".format(self.head)

	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next

			if node == self.tail.next:
				break
			
	# search magic method, # O(N)
	def __contains__(self, value: Any):
		for node in self:
			if node.value == value:
				return True
		return False

	def __len__(self): # O(1)
		return self._size	

	# adding value to the end, O(1)
	def append(self, value: Any):
		new_node: SNode = SNode(value)
		if self.head is None:
			self.head = new_node
			self.tail = new_node
			self.tail.next = self.head

		else: # at the end
			self.tail.next = new_node
			self.tail = new_node
			self.tail.next = self.head
	
		self._size += 1
	
	# clearing all values O(1)
	def clear(self):
		self.head = None
		self.tail.next = None
		self.tail = None
		self._size = 0
	
	def insert(self, value: Any, location: int):
		new_node: SNode = SNode(value)

		# case when head is null, or location is at the end 
		if self.head is None or location == -1:
			self.append(value)
		
		elif location == 0: # at the beginning
			new_node.next = self.head
			self.head = new_node
			self.tail.next = self.head
		
		# Case when position doesn't make sense, just append
		elif location >= self._size - 1: 
			self.append(value)

		else: # at the middle or some position
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			
			next_node = temp_node.next
			temp_node.next = new_node
			new_node.next = next_node

			if temp_node == self.tail:
				next_node = self.tail.next
				self.tail = new_node
				self.tail.next = next_node

		self._size += 1
	
	def count(self, value: Any):
		count = 0
		for node in self:
			if node.value == value:
				count += 1
		return count

	def get(self, location: int, default: Any = None):
		if self.head is None:
			raise Exception("Empty Linked list")

		if location == -1:
			return self.tail.value
		
		index = 0
		for node in self:
			if index == location:
				return node.value
			index += 1
		return default
		
	def delete(self, location: int):
		if self.head is None:  # no elements
			raise Exception("Empty Linked list")

		elif location == 0: # deleting head
			if self.head == self.tail: # when there's just one element
				self.head = None
				self.tail.next = None
				self.tail = None
			else:
				self.head = self.head.next # multiple element
				self.tail.next = self.head

		elif location == -1: # deleting last element
			if self.head == self.tail:
				self.head = None
				self.tail = None
			else:
				node = self.head
				while node:
					if node.next == self.tail:
						break
					node = node.next
				node.next = self.head
				self.tail = node

		else: # deleting node from any giving location
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			next_node = temp_node.next
			temp_node.next = next_node.next
		self._size -= 1


# Double Linked List Implementation
class DNode:
	def __init__(self, value):
		self.value = value
		self.next = None
		self.prev = None

	def __str__(self):
		return "Node | {}".format(self.value)

	def __repr__(self):
		return self.__str__()


class DLinkedList:
	def __init__(self, iterable: Optional[Iterable] = None):
		self.head = None
		self.tail = None
		self._size = 0

		if iterable:
			for x in iterable:
				self.append(x)

	def __str__(self):
		return "<DLinkedList: Head | {}>".format(self.head)

	# traverse magic method, # O(N)
	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next

	# search magic method, # O(N)
	def __contains__(self, value: Any):
		for node in self:
			if node.value == value:
				return True
		return False

	def __len__(self): # O(1)
		return self._size

	# reverse traverse magic method, # O(N)
	def __reversed__(self):
		node = self.tail

		while node:
			yield node
			node = node.prev

	def append(self, value: Any):
		new_node: DNode = DNode(value)
		if self.head is None:
			self.head = new_node
			self.tail = new_node

		else: # at the end
			self.tail.next = new_node
			new_node.prev = self.tail
			self.tail = new_node
	
		self._size += 1
	
	def insert(self, value: Any, location: int):
		new_node = DNode(value)

		if self.head is None or location == -1:
			self.append(value)
		
		elif location == 0:
			new_node.next = self.head
			self.head.prev = new_node
			self.head = new_node

		# Case when position doesn't make sense, just append
		elif location >= self._size - 1: 
			self.append(value)
		
		else:
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			
			next_node = temp_node.next 
			next_node.prev = new_node
			temp_node.next = new_node
			new_node.next = next_node
			new_node.prev = temp_node

			if temp_node == self.tail:
				self.tail = new_node

		self._size += 1

	def get(self, location: int, default: Any = None):
		if self.head is None:
			raise Exception("Empty Linked list")

		if location == -1:
			return self.tail.value
		
		index = 0
		for node in self:
			if index == location:
				return node.value
			index += 1
		return default

	def count(self, value: Any):
		count = 0
		for node in self:
			if node.value == value:
				count += 1
		return count

	def clear(self):
		node = self.head
		while node:
			node.prev = None
			node = node.next

		self.head = None
		self.tail = None
		self._size = 0

	def delete(self, location: int): # O(N)
		if self.head is None:  # no elements
			raise Exception("Empty Linked list")

		elif location == 0: # deleting head
			if self.head == self.tail: # when there's just one element
				self.head = None
				self.tail = None
			else:
				self.head = self.head.next # multiple element
				self.head.prev = None

		elif location == -1: # deleting last element
			if self.head == self.tail:
				self.head = None
				self.tail = None
			else:
				self.tail = self.tail.prev
				self.tail.next = None

		else: # deleting node from any giving location
			temp_node = self.head
			index = 0
			while index < location - 1: # get to node before the one to deleted
				temp_node = temp_node.next
				index += 1
			to_delete = temp_node.next
			temp_node.next = to_delete.next
			to_delete.next.prev = temp_node
		self._size -= 1


# Circular Doubly Linked List
class CDLinkedList:
	def __init__(self, iterable: Optional[Iterable] = None):
		self.head = None
		self.tail = None
		self._size = 0

		if iterable:
			for x in iterable:
				self.append(x)

	def __iter__(self):
		node = self.head
		while node:
			yield node
			if node == self.tail:
				break
			node = node.next

	def __reversed__(self):
		node = self.tail
		while node:
			yield node
			if node == self.head:
				break
			node = node.prev
	
	def __contains__(self, value: Any):
		for node in self:
			if node.value == value:
				return True
		return False
	
	def __len__(self):
		return self._size
	
	def append(self, value: Any):
		node: DNode = DNode(value) 
		if self.head is None:
			self.head = node
			self.tail = node
			self.tail.next = self.head
			self.head.prev = self.tail
		else:
			node.next = self.head
			node.prev = self.tail
			self.tail.next = node
			self.tail = node
		self._size += 1

	def insert(self, value: Any, location: int):
		new_node = DNode(value)

		if self.head is None or location == -1:
			self.append(value)
		
		elif location == 0:
			new_node.next = self.head
			new_node.prev = self.tail
			self.head.prev = new_node
			self.head = new_node
			self.tail.next = self.head

		# Case when position doesn't make sense, just append
		elif location >= self._size - 1: 
			self.append(value)
		
		else:
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			
			next_node = temp_node.next 
			next_node.prev = new_node
			temp_node.next = new_node
			new_node.next = next_node
			new_node.prev = temp_node

			if temp_node == self.tail:
				self.tail = new_node
				self.tail.next = self.head
		self._size += 1

	def get(self, location: int, default: Any = None):
		if self.head is None:
			raise Exception("Empty Linked list")

		if location == -1:
			return self.tail.value
		
		index = 0
		for node in self:
			if index == location:
				return node.value
			index += 1
		return default

	def count(self, value: Any):
		count = 0
		for node in self:
			if node.value == value:
				count += 1
		return count

	def clear(self):
		node = self.head
		self.tail.next = None
		while node:
			node.prev = None
			node = node.next

		self.head = None
		self.tail = None
		self._size = 0

	def delete(self, location: int): # O(N)
		if self.head is None:  # no elements
			raise Exception("Empty Linked list")

		elif location == 0: # deleting head
			if self.head == self.tail: # when there's just one element
				self.head = None
				self.tail = None
			else:
				self.head = self.head.next # multiple element
				self.head.prev = self.tail
				self.tail.next = self.head

		elif location == -1: # deleting last element
			if self.head == self.tail:
				self.head = None
				self.tail = None
			else:
				self.tail = self.tail.prev
				self.tail.next = self.head
				self.head.prev = self.tail

		else: # deleting node from any giving location
			temp_node = self.head
			index = 0
			while index < location - 1: # get to node before the one to deleted
				temp_node = temp_node.next
				index += 1
			to_delete = temp_node.next
			temp_node.next = to_delete.next
			to_delete.next.prev = temp_node
		self._size -= 1



# A more generic Linkedlist implementation for attempting interview questions
class Node:
	def __init__(self, value):
		self.value = value
		self.next = None
		self.prev = None
	
	def __str__(self) -> str:
		return "Node | {}".format(self.value)

	def __repr__(self):
		return self.__str__()

	def __eq__(self, obj) -> bool:
		if hasattr(obj, "value"): # and isinstance(obj, self.__class__)
			return self.value == obj.value
		return False

	def __ne__(self, obj) -> bool: # return not self.__eq__
		if hasattr(obj, "value"):
			return self.value != obj.value
		return False 

class Linkedlist:
	def __init__(self, iterable: Optional[Iterable] = None) -> None:
		self.head = None
		self.tail = None
		self._size = 0
	
		if iterable:
			for x in iterable:
				self.append(x)
	
	def __iter__(self):
		node = self.head
		while node:
			yield node
			node = node.next
			# if node == self.tail:
			# 	break

	def __str__(self):
		return " -> ".join(str(node.value) for node in self)

	def __len__(self):
		return self._size
	
	def append(self, value: Any):
		node: Node = Node(value)
		if self.head is None:
			self.head = node
			self.tail = node
		else:
			self.tail.next = node
			self.tail = node
		self._size += 1
	
	def clear(self):
		self.head = None
		self.tail = None
	
	def generate(self, number: int, min_value: int, max_value: int):
		self.clear()
		for i in range(number):
			value = random.randint(min_value, max_value)
			self.append(value)
		
		return self

	def delete(self, location: int):
		if self.head is None:  # no elements
			raise Exception("Empty Linked list")

		elif location == 0: # deleting head
			if self.head == self.tail: # when there's just one element
				self.head = None
				self.tail = None
			else:
				self.head = self.head.next # multiple element

		elif location == -1: # deleting last element
			if self.head == self.tail:
				self.head = None
				self.tail = None
			else:
				node = self.head
				while node:
					if node.next == self.tail:
						break
					node = node.next
				node.next = None
				self.tail = node

		else: # deleting node from any giving location
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			next_node = temp_node.next
			temp_node.next = next_node.next
		self._size -= 1

	def get(self, location: int, default: Any = None):
		if self.head is None:
			raise Exception("Empty Linked list")

		if location == -1:
			return self.tail.value
		
		index = 0
		for node in self:
			if index == location:
				return node.value
			index += 1
		return default

	# insert method, # O(N)
	def insert(self, value: Any, location: int):  
		new_node: SNode = SNode(value)

		# case when head is null, or location is at the end 
		if self.head is None or location == -1:
			self.append(value)

		elif location == 0: # at the beginning
			new_node.next = self.head
			self.head = new_node
			
		# Case when position doesn't make sense, just append
		elif location >= self._size - 1: 
			self.append(value)

		else:
			temp_node = self.head
			index = 0
			while index < location - 1:
				temp_node = temp_node.next
				index += 1
			
			next_node = temp_node.next
			temp_node.next = new_node
			new_node.next = next_node

			if temp_node == self.tail:
				self.tail = new_node

		self._size += 1


# write code to remove duplicates from an unsorted linkedlist with values
# 1,2,1,2,3,4
def remove_duplicates(ll: Linkedlist):
	if ll.head is None:
		return
	
	node = ll.head
	visited = [node.value]
	while node.next:
		if node.next.value in visited:
			node.next = node.next.next
		else:
			visited.append(node.next.value)
			node = node.next
	
	return ll


# write code to remove duplicates from an unsorted linkedlist with values
# 1,2,1,2,3,4. Do not use a temporary buffer.
def remove_duplicates_two(ll: Linkedlist):
	if ll.head is None:
		return
	
	node = ll.head
	while node:
		runner = node
		while runner.next:
			if runner.next.value == node.value:
				runner.next = runner.next.next
			else:
				runner = runner.next
		node = node.next
	
	return ll


# Implement an algorithm to find the nth to last value of a singly linkedlist
# example: ll = 27 -> 21 -> 30 -> 20 -> 25 -> 21 -> 47 -> 48, n =2
# ans: 47 (this is the second (n=2) to the last element)
def nth_to_last(ll, n):
	pointer1 = ll.head
	pointer2 = ll.head

	for i in range(n):
		if pointer1 is None:
			return None
		pointer1 = pointer1.next 

	while pointer1:
		pointer1 = pointer1.next
		pointer2 = pointer2.next

	return pointer2


# write code to partition a linkedlist around a value x, 
# such that all nodes less than x come before all nodes greater than x.
def partition_ll(ll, x):
	new_ll = Linkedlist()

	for node in ll:
		if node.value > x:
			new_ll.append(node.value)
		else:
			new_ll.insert(node.value, 0)
	return new_ll


# You have two numbers represented by a linkedlist, where each node contains
# a single digit. The digits are stored in reverse order, such that the last
# digit is at the head of the list.
# Write a function that adds the two numbers and returns the sum as a linkedlist
# e.g:
# linkedlist1 = 7 -> 1 -> 6 = 617
# linkedlist2 = 5 -> 9 -> 2 = 295 
# sum: 617 + 295 = 912 = 2 -> 1 -> 9

def linkedlist_sum(ll1, ll2):
	n1 = int("".join(reversed([str(node.value) for node in ll1])))
	n2 = int("".join(reversed([str(node.value) for node in ll2])))
	nsum = n1 + n2
	return Linkedlist(reversed([x for x in str(nsum)]))

def linkedlist_sum2(ll1, ll2):
	n1 = ll1.head
	n2 = ll2.head
	ll = Linkedlist()
	carry = 0

	while n1 or n2:
		result = carry
		if n1:
			result += n1.value
			n1 = n1.next
		if n2:
			result += n2.value
			n2 = n2.next

		ll.append(result % 10)
		carry = result // 10
	return ll


# Given two (singly) linkedlist, determine if the two lists intersect. Return the 
# intersecting node. Note that intersection is defined based on reference, not value.
# That is, if the kth node of the first linkedlist is the exact same node (by reference) 
# as the jth node of the second linkedlist, then they are intersecting.
def node_intersection(ll1, ll2):
	if ll1.tail is not ll2.tail:
		return False

	len1 = len(ll1)
	len2 = len(ll2)
	shorter = ll1 if len1 < len2 else ll2
	longer = ll2 if len1 < len2 else ll1

	diff = len(longer) - len(shorter)
	lnode = longer.head
	snode = shorter.head

	for i in range(diff):
		lnode = lnode.next
	
	while shorter is not longer:
		lnode = lnode.next
		snode = snode.next

	return lnode

	
# linkedlist = CDLinkedList()
# linkedlist = SLinkedList()
# linkedlist.append(0)
# linkedlist.append(1)
# linkedlist.append(0)
# linkedlist.append(4)

# print([node for node in linkedlist])
# print([node for node in reversed(linkedlist)])

# linkedlist.delete(1)
# linkedlist.insert(1, 5)
# linkedlist.insert(0, 0)
# linkedlist.insert(2, 2)
# linkedlist.insert(3, 3)
# linkedlist.insert(4, -1)

# for node in reversed(linkedlist): print(node.prev)
# for node in linkedlist: print(node)


# linkedlist.clear()
# print([node for node in linkedlist])
# print([node for node in reversed(linkedlist)])

# print(linkedlist.get(-1))
# print(linkedlist.count(1))


def print_nodes(head):
    node = head
    while node:
        print("node val:", node.val)
        node = node.next

def nodes_to_list(head):
    vals = []
    node = head
    while node:
        vals.append(node.val)
        node = node.next
    return vals

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create(head, lst):
    if not lst:
        return head
    
    if not head:
        head = ListNode(lst[0])
        lst = lst[1:]
    
    node = head
    for x in lst:
        new = ListNode(x)
        node.next = new
        node = new

    return head


# Given the heads of two singly linked-lists headA and headB, return the node at which the two lists intersect. 
# If the two linked lists have no intersection at all, return null.
def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
	node1 = headA
	store = set()
	while node1:
		store.add(node1)
		node1 = node1.next

	node2 = headB
	while node2:
		if node2 in store:
			return node2
		node2 = node2.next