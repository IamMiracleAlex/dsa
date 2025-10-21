# Linked List
A linked list is made up of independent nodes that may contain any type of data and each node has a reference to the next node in the link.


## Linked lists vs Arrays
- Elements of linked list are independent objects - For arrays, the cells even when deleted still exists in memory after items might have been shifted to the left
  
- Variable size: The size for a Linked list is not predefined, but arrays size is predefined

- insertion and removals are very efficient with linked list compared to arrays - since we just have to change the link. For arrays each element will move to the left which can be very expensive for large arrays
  
- Accessing elements in arrays are more efficient since there're indexed. We can use the index to locate them. But for linkedlist, we would have to iterate over all elements.

## Types of LinkedList
- `Singly linked list` - this is the simplest type of linkedlist in which each node stores data and reference for the next node.
The reference of the last node is always null.

- `Circular Singly Linked list` - This is similar to *singly linked list*. The only difference is that the last node stores reference to the first node.
The reference of the last node points to the first node.

- `Doubly Linked list` - In this type of linkedlist, we have two references in each node. Reference to the previous node and reference to the next node.
This provides flexibility of going both directions.

- `Circular Doubly Linked list` - This is similar to *doubly linked list*. The difference is that the last node stores reference to the first node (as it's `next` node), and the first node stores reference to the last node (as it's `previous` node).
This gives flexibility of circular traversing.

## Linked list in memory
the elements of a linked list are not contigious in memory. It can be stored anywhere in memory with link to the next node.

## How to create a singly linked list
- create head and tail and initialise with null
- create a blank node and assign a value to it. Set it's reference to null
- Link head and tail with this node
