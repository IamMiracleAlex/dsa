# Sorting

## Definition
Sorting refers to arranging data in a particular format either descending or ascending order

## Types of Sorting Algorithms
1. Space used
	- In place
	- Out of place
2. Stability
	- stable
	- unstable

In place sorting: - Sorting algorithms which does not require any extra space for sorting. e.g burble sort
Out of place sorting: - Sorting algorithm which requires an extra space for sorting, e.g merge sort
Stable sorting: - If a sorting algorithm after sorting the contents does not change the sequence of similar content in which they appear, then this is called stable sorting, e.g insertion sort
Unstable Sort: - if the sorting algorithm changes the sequence of similar content, then its called unstable sorting, e.g quick sort

## Sorting Terminologies
- Increasing order - if successive element is greater than the previous one, e.g 1,3,5,7,9,11
- Decresing order: if the successive element is less than the previous one, e.g 11,9,7,5,3,1
- Non increasing order: If successive element is less than or equal to its previous element in the sequenece, e.g 11,9,7,5,5,3,1
- Non decreasing order: If the successive element is greater than or equal to its previous element in the sequence, 1,3,5,7,7,9,11

## Popular sorting algorithms
- Bubble sort
- Selection sort
- Insertion sort
- Bucket sort
- Merge sort
- Quick sort
- Heap sort
  
Bubble sort: - We repeatedly compare each pair of adjacent items and swap them if they are in the wrong order. This is also referred to as Sinking sort. It is memory efficient, but not time efficient

Selection sort - We repeatedly find the minimum element and move it to the sorted part of array to make unsorted part sorted. It is memory efficient, but not time efficient.

Insertion sort - We divide the array into two part, take first element from unsorted array and find its position in a sorted array. Repeat until unsorted array is empty. It is memory efficient, but not time efficient.

Bucket sort - Create buckets and distribute elements of array into buckets. We sort the buckets individually and merge them after sorting.
Number of buckets = round(sqare root(no of elements)). e.g round(sqrt(9)) => 3
Appropriate bucket = ceil(value * no of buckets / max_value).
Relatively more time efficient, but not space efficient.

Merge sort - is a divide and conquer algorithm. We divide the input array into halves and we keep halving recursively until they become too small that cannot be broken further, then merge halves by sorting them,

Quick sort-  works with pivots and swaps.


Heap Sort - It's better with arrays and not linkedlists
Here we extract elements from the heap and add them to an array - while heapifying the heap tree on every extraction to balance the tree and keep to the heap rule. At the end, the array will contain sorted elements from the heap.
