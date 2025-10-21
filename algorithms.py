### DO NOT DELETE THIS ALGORITHMS

def linear_search():
    # search through list with condition
    pass

def binary_search(hi, lo, condition):
    while lo <= hi:
        mid = (lo + hi) // 2
        result = condition(mid) #condition is a func
        if result == 'found':
            return mid

        elif result == 'left':
            hi = mid - 1 

        else:
            lo = mid + 1
    return -1

def bubble_sort(nums):
    nums = nums.copy()

    for _ in range(len(nums) - 1):
        for i in range(len(nums) - 1):
            if nums[i] > nums[i+1]:
                nums[i], nums[i+1] = nums[i+1], nums[i]
    return nums            

def insertion_sort(nums):
    nums = nums.copy()

    for i in range(len(nums)):
        cur = nums.pop(i)
        j = i - 1
        while j >= 0 and nums[j] > cur:
            j -= 1
        nums.insert(j+1, cur)

    return nums

# helper func to merge sorts
def merge(nums1, nums2):
    merged = []
    i, j = 0, 0

    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i])
            i += 1
        else:
            merged.append(nums2[j])
            j += 1

    nums1_tail = nums1[i:]
    nums2_tail = nums2[j:]

    return merged + nums1_tail + nums2_tail          

def merge_sort(nums):

    if len(nums) <= 1:
        return nums

    # get mid point, left and right part of list
    mid = len(nums) // 2
    left = nums[:mid]
    right = nums[mid:] 

    # solve for each half recursively
    left_sorted, right_sorted = merge_sort(left), merge_sort(right)
    sorted_nums = merge(left_sorted,  right_sorted)

    return sorted_nums

# longest common subsequence
def lcq_recursive(seq1, seq2, idx1=0, idx2=0):
    # Check if either of the sequences is exhausted
    if idx1 == len(seq1) or idx2 == len(seq2):
        return 0
    
    # Check if the current characters are equal
    if seq1[idx1] == seq2[idx2]:
        return 1 + lcq_recursive(seq1, seq2, idx1+1, idx2+1)
    # Skip one element from each sequence
    else:
        return max(lcq_recursive(seq1, seq2, idx1+1, idx2), 
                   lcq_recursive(seq1, seq2, idx1, idx2+1))   

# longest common subsequence with dynamic programming
def lcs_dp(seq1, seq2):
    n1, n2 = len(seq1), len(seq2)
    table = [[0 for x in range(n2+1)] for x in range(n1+1)]

    for i in range(n1):
        for j in range(n2):
            if seq1[i] == seq2[j]:
                table[i+1][j+1] = 1 + table[i][j]

            else:
                table[i+1][j+1] = max(table[i][j+1], table[i+1][j])
    return table[-1][-1]            

