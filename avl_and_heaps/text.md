# AVL Trees

## Definition
An AVL tree is a self balancing Binary Search Tree (BST) where the difference between heights of left and right subtrees cannot be more than one for all nodes

## Why we need AVL Trees
- helps us to balance BST
- By balancing, operations in BST become more time efficient
  
## Four rotation conditions for AVL trees
- left left condition (Do a right rotation)
- left right condition ( Do a left rotation, then a right rotation)
- right right condition (Do a left rotation)
- right left condition (Do right rotation, then a left rotation)

------------------------------------------------------------------------------------------------------

# Binary Heaps

## Definition
A binary heap is a binary tree with the following properties
- A binary heap is either min heap or max heap. In a min binary heap, the key at root must be minimum among all keys present in the binary heap. The same property must be recursively true for all nodes in the binary tree.
- It's a complete tree (All levels are completely filled except possibly the last level and the last level has all keys as left as possible). This property of Binary Heap makes them suitable to be stored in an array.
- Min & Max heaps. The parent must be less than or equal to the value of the children for mininum heap and conversely for maximum heaps.