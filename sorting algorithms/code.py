# Sorting Algorithms

# time O(N^2), space O(1)
def burble_sort(lst):
	for i in range(len(lst)-1):
		for j in range(len(lst)-i-1):
			if lst[j] > lst[j+1]:
				lst[j], lst[j+1] = lst[j+1], lst[j]
	return lst

# time O(N^2), space O(1)
def selection_sort(lst):
	for i in range(len(lst)):
		min_index = i
		for j in range(i+1, len(lst)):
			if lst[min_index] > lst[j]:
				min_index = j
		lst[i], lst[min_index] = lst[min_index], lst[i]
	return lst

# time O(N^2), space O(1)
def insertion_sort(lst):
	for i in range(1, len(lst)):
		key = lst[i]
		j = i - 1
		while j>= 0 and key < lst[j]:
			lst[j+1] = lst[j]
			j -= 1
		lst[j+1] = key
	return lst

# time O(N^2) - time can be O(NlogN) if we use quick sort-
# space O(N)
def bucket_sort(lst):
	import math

	num_of_buckets = round(math.sqrt(len(lst)))
	max_value = max(lst)
	buckets = [] # [[], [], ...]
	for i in range(num_of_buckets):
		buckets.append([])
	
	for j in lst:
		bucket_index = math.ceil(j * num_of_buckets / max_value) - 1 # minus one because of zero index
		buckets[bucket_index].append(j)
	
	# sort all buckets
	for x in range(num_of_buckets):
		buckets[x] = insertion_sort(buckets[x])

	result = []
	for bucket in buckets:
		result.extend(bucket)
	
	return result

# time O(N)
def merge(lst, left, mid, right):
	n1 = mid - left + 1
	n2 = right - mid

	L = [0] * n1
	R = [0] * n2

	for i in range(n1):
		L[i] = lst[left+i]

	for j in range(n2):
		R[j] = lst[mid+1+j]
	
	i = 0
	j = 0
	k = left
	while i < n1 and j < n2:
		if L[i] <= R[j]:
			lst[k] = L[i]
			i += 1
		else:
			lst[k] = R[j]
			j += 1
		k += 1
	while i < n1:
		lst[k] = L[i]
		i += 1
		k += 1
	while j < n2:
		lst[k] = R[j]
		j += 1
		k += 1


# time O(NlogN), space O(N)
def merge_sort(lst, left, right):
	if left < right:
		mid = (left + (right - 1)) // 2
		merge_sort(lst, left, mid)
		merge_sort(lst, mid+1, right)
		merge(lst, left, mid, right)
	
	return lst

def swap(lst, index1, index2):
	temp = lst[index1]
	lst[index1] = lst[index2]
	lst[index2] = temp

def pivot(lst, pivot_index, end_index):
	swap_index = pivot_index
	for i in range(pivot_index+1, end_index+1):
		if lst[i] < lst[pivot_index]:
			swap_index += 1
			swap(lst, swap_index, i)
	swap(lst, pivot_index, swap_index)
	return swap_index

def quick_sort_helper(lst, left, right):
	if left < right:
		pivot_index = pivot(lst, left, right)
		quick_sort_helper(lst, left, pivot_index-1)
		quick_sort_helper(lst, pivot_index+1, right)
	return lst

# time log(N)
def quick_sort(lst):
	return quick_sort_helper(lst, 0, len(lst)-1)

def heapify(lst, n, i):
	smallest = i
	l = 2*i + 1
	r = 2*i + 2
	if l < n and lst[l] < lst[smallest]:
		smallest = l
	if r < n and lst[r] < lst[smallest]:
		smallest = r
	
	if smallest != i:
		lst[i], lst[smallest] = lst[smallest], lst[i]
		heapify(lst, n, smallest)

# time O(NlogN), O(1)
def heap_sort(lst):
	n = len(lst)
	for i in range(n//2 - 1, -1, -1):
		heapify(lst, n, i)
	
	for i in range(n-1, 0, -1):
		lst[i], lst[0] = lst[0], lst[i]
		heapify(lst, i, 0)
	lst.reverse()
	return lst




lst = [1,4,2,9,3,5,6]
print(lst)
print(heap_sort(lst))