# Trie

## Definition
A trie is a tree-based  data structure that organises information in a hierarchy.

## Properties
- It is typically used to store or search strings in a space and time efficient way
- Any node in trie can store non repetitive multiple characters
- Every node stores link of the next character of the string
- Every node keeps track of 'end of string'
  
## Why we need Trie
- Spelling checker
- Auto completion
  

## common operations on trie
- creation of trie
- insertion of values to trie
- Search of values in trie
- deletion from trie
  
## Creation
Cases:
- Trie is blank
- New string's prefix is common to another strings prefix

## Deletion
- Some other prefix of string is same as the one that we want to delete (API, APPLE)
  - solution: start deleting from leaf
- The string is a prefix of another string (API, APIS)
  - Just remove the end of string flag from the word we want to delete
- Other string is a prefix of this string (APIS, AP)
- Not any string depends on this string (K)



# Hashing

## Definitions
Hashing is a method of sorting and indexing data. The idea behind hashing is to allow large amounts of data to indexed using keys commonly created by formulas

## Why we need hashing
- It is time efficient in case of search operations


## Hash Terminologies
- Hash function- it's a function that can be used to map arbitrary size to data of fixed size
- Key - input data by user
- Hash Value - A value that is returned by the hash function
- Hash table - It is a datastructure which implements an associative array abstract data type. a structure that can map keys to values
- Collision: A collission occurs when two different keys produce the same has value
  
## Properties of a good hash fucntion
- It distributes hash values uniformly accross hash tables
- It has to use all input data

## Collision Resolution Techniques
1. Direct chaining
2. Open addressing
   - Linear Probing
   - Quadratic probing
   - Double hashing

Direct chaining:- implements the buckets as a linkedlist. Colliding elements are stored in this lists
Open Addressing: Colliding elements are store in other vacant buckets. During storage and the lookup is done via probing. Linear probing is doing by going to the next index. Quadratic probing is done by generating the next storage index using a quadratic polynomial. For double hashing we do a first and second hash on the key,then use the sum of the hash values as index.

## Case when Hash table is full
For direct chaining, hash table when not be full
For open addressing - create 2X size of current hash table and recall hashing for current keys


## Pros and Cons of collision resolution techniques
Direct Chaining
- Hash table never gets full
- Hug linkedlist causes performance issues (Time complexity for search)
  
Open Addressing
- Easy implementation
- When hash table is full, creation of new hash table affects performance (time complexity for search operation)
  
  