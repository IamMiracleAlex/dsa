
# time O(N), space O(1)
def linear_search(array, value):
	for x in array:
		if x == value:
			return True
	return False

# time O(logN), space (1)
def binary_search(array, value):
	start = 0
	end = len(array) - 1
	middle = (start + end) // 2

	while array[middle] != value and start <= end:
		if value < array[middle]:
			end = middle - 1
		else:
			start = middle + 1
		middle = (start + end) // 2

	if array[middle] == value:
		return True
	return False

arr = [1,2,3,4,5,6,7,8]
value = 20
print(binary_search(arr, value))