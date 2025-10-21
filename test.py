
# check null, invalid inputs
# write comments
# attempt all questions
# explain your code
# Think through before writing

# the coding problem of aabbcc -> 2a2b2c, aabbcca -> 2a2b2c1a

# def solve(st):
# 	count = 0
# 	prev = ""
# 	arr = []
# 	if not st:
# 		return ""

# 	for ch in st:
# 		print(arr)
# 		if prev == "":
# 			prev = ch
# 			count = 1
# 		elif ch == prev:
# 			count += 1
# 			prev = ch
# 		else:
# 			arr.append(count)
# 			arr.append(prev)
# 			prev = ch
# 			count = 1
# 	arr.append(count)
# 	arr.append(prev)
# 	return "".join(str(x) for x in arr)

# print(solve("aabbcca"))


# def solve(s, k):
# 	l = 0
# 	n = len(s) 
# 	count = 0
        

# 	if not s or len(set(s)) == 1:
# 		return 0

# 	while l < n-k+1:
# 		# print(l, l+k)
# 		# print(s[l:l+k])

# 		new_str = s[:l] + s[l:l+k][::-1] + s[l+k:]
# 		if new_str < s:
# 			count += 1
# 		# print(new_str)
# 		# if l+ k == n:
# 		# 	break
# 		l += 1
    
# 	return count

# print(solve("ababa", 2))
# print(solve("", 2))
# print(solve("amazon", 3))


# def solve(review, prohibitedWords):
# 	# move through all substrings,
# 	# check if prohibited word is in any
# 	# keep track of the longest word so far, return the longest
# 	length = 0
# 	i = 0
# 	j = 1
# 	n = len(review)
# 	while i < n and j <= n:
# 		sub_str = review[i:j+1]
# 		# print(sub_str)
# 		for word in prohibitedWords:
# 			if not word in sub_str.lower():
# 				print("length,", len(sub_str))
# 				length = max(length, len(sub_str))
                
# 		j += 1
# 		if j == n :
# 			i += 1
# 			j = 0
# 	return length

# print(solve("FastDeliveryOkayProduct", ["eryoka", "yo", "eli"]))
# print(solve("", 2))
# print(solve("amazon", 3))

# def wave(word):
# 	new = []
# 	i = 0
# 	for word in [word] * len(word):
# 		s = ""
# 		for j, c in enumerate(word):
# 			if not c.isspace() and i == j:
# 				s += c.upper()
# 			elif i != j:
# 				s += c
# 			elif c.isspace() and i == j:
# 				s = ""
# 				break
# 		if s:
# 			new.append(s)
        
# 		i += 1
# 	return new

# # print(wave("hello"))
# print(wave("two words"))

# def queue_time(customers, ch):
# 	if not customers: # case 1
# 		return 0
    
# 	if ch == 1:
# 		return sum(customers)
    
# 	if len(customers) == 1:
# 		return customers[0]
    
# 	if max(customers) < ch:
# 		return max(customers)
    
# 	return round(sum(customers) / ch)





# def valid_word(seq: list[str], word: str):
#     if not seq: return False

#     min_len = len(min(seq, key=len))
#     max_len = len(max(seq, key=len))
#     i = 0  # first pointer
#     j = min_len

#     # while j < len(word):
#     while True:
#         w = word[i:j]
#         print(w)
#         if w in seq:
#             if j >= len(word):
#                 return True
#             i = j
#             j += min_len
            
#         else:
#             if j >= len(word):
#                 return False
#             j += 1
#         # if j - i > max_len:
#         #     return False
#     return True

# # print(valid_word(['ab', 'bc'], 'abc'))
# # print(valid_word(['code', 'wars'], 'codewar'))
# # print(valid_word(['code', 'wars'], 'codewars'))
# word = "hiyepybgpjfmugviiawtwqtqfqmuqtqfqxndzcc"
# seq = ['cc', 'pj', 'qtqfq', 'm', 'mu', 'iriw', 'ug', 'hsqr', 'viia', 'zy', 'twcid', 'pjfm', 'pybg', 'jbn', 'zvaws', 'y', 'am', 'ctji', 'zht', 'pikv', 'yf', 'am', 'hiye', 'emx', 'xndz', 'wtw'] 
# print(valid_word(seq, word))


# import math

# def get_next_ps(num):
#     highest = int(math.sqrt(num))
#     return highest ** 2

# def sq_in_rect(lng, wdth):
#     if lng == wdth: return None

#     sq = []
#     num = lng * wdth
#     while num > 0:
#         ps = get_next_ps(num)
#         sq.append(int(math.sqrt(ps)))
#         num = num - ps
#     return sq

    
# print(sq_in_rect(3, 5))
# def string_expansion(s):
#     f = ''
#     for i in range(len(s)-1):
#         if s[i].isdigit():
#             pass
#         elif s[i-1].isdigit() and s[i].isalpha():
#             f += s[i] * int(s[i-1]) 
#             if s[i+1].isalpha():
#                 f += s[i+1] * int(s[i-1]) 
#         elif s[i].isalpha():
#             f += s[i]
#         else: 
#             if s[i+1].isalpha():
#                 f += s[i+1] * int(s[i]) 
#     return f

# def string_expansion(s):
#     if not s or s.isdigit():
#         return ""
    
#     if len(s) == 2:
#         if s[0].isdigit() and s[1].isalpha():
#             return int(s[0]) * s[1]
#     if len(s) == 1:
#         return s[0]
#     for i in range(len(s)-1):
#         if s[i+1].isdigit():
#             break
#     return int(s[0]) * s[1:i+1] + string_expansion(s[i+1:])

# print(string_expansion('7m3j4ik2a')) # 'mmmmmmmjjjiiiikkkkaa'

# def print_nodes(head):
#     node = head
#     while node:
#         print("node val:", node.val)
#         node = node.next

# def nodes_to_list(head):
#     vals = []
#     node = head
#     while node:
#         vals.append(node.val)
#         node = node.next
#     return vals

# # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# def create(head, lst):
#     if not lst:
#         return head
    
#     if not head:
#         head = ListNode(lst[0])
#         lst = lst[1:]
    
#     node = head
#     for x in lst:
#         new = ListNode(x)
#         node.next = new
#         node = new

#     return head

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
        
# import math


# def solution(head):
#     new = []
#     lst = nodes_to_list(head)
#     for i in range(len(lst)-1):
#         g = math.gcd(lst[i], lst[i+1])
#         new.append(lst[i])
#         new.append(g)
#         new.append(lst[i+1])
#     # node = head
#     # head2 = ListNode(head.val)
#     # node2 = head2
#     # while node:

#     #     # new = ListNode(math.gcd(node.val, node.next.val))
#     #     new = ListNode(0)
#     #     new.next = node.next
#     #     node2.next = new
#     #     node2 = new
          
#     #     node = node.next
#     # return head2
#     return new

# head = create(None, [18, 6, 10, 3])
# head = solution(head)
# print(head)
# # print_nodes(head)


# def pythagorean_triple(integers):
#     # return True if it is possible to form a Pythagorean triple with the 3 integers
#     # return False if it is not possible
#     mx = max(integers)
#     sz = sum([x**2 for x in integers if x != mx])
#     return mx**2 == sz

# integers = [3,4,5]
# print(pythagorean_triple(integers))








# def alt_sub(X):
#     n = len(X)
#     if n < 2:
#         return n
    
#     l = 0
#     r = 1
#     count = 1
#     longest = 0

#     while r < n:
#         if X[l] == X[r]:
#             longest = max(longest, count)
#             count = 1
#         else:
#             count += 1
#         l += 1
#         r += 1
#     return max(longest, count)

# X = [0,1,0,1,0]
# X  = [0,1,0,1,1,0,1,0,1,0]
# X = [1,1]
# print(alt_sub(X))


# def frogs(X, S, Y):
#     '''
#     X is frogs
#     S is tongues
#     Y is flies
#     '''
#     res = []
#     for x, s in zip(X, S):
#         count = 0
#         for y in Y: 
#             if abs(x-y) <= s:
#                 count += 1
#         res.append(count)

#     return res 

# X = [1,4,5]
# # X = [3]
# # X = []
# S = [2,3,5]
# # S = [5]
# # Y = [2,3,5]
# Y = []
# # Y = [7,1,2,6,4,5,3,0,8]
# print(frogs(X, S, Y))



def clean_csv(filename, dest_file=""):
    import csv

    with open(filename, "r") as new_file:
        reader = csv.DictReader(new_file)
        for row in reader:
            val = row.get("Mobile Phone")

            val = val.replace(" ", "")
            val = val.replace("-", "")
            print(val)
            # print(val, end=",")

            # with open(dest_file, 'wb+') as dest:
            # 	dest.write(val)


# clean_csv(filename="/Users/x/Downloads/Contact Archive/Sept 2025.csv")
clean_csv(filename="/Users/x/Downloads/Oct 2025.csv")
# clean_csv(filename="/Users/x/Downloads/Contacts.csv")

# # from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor



# Given a string s and an integer k, return the maximum number of vowel letters in any substring of s with length k.

# Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.

#  

# Example 1:

# Input: s = "abciiidef", k = 3

# Output: 3

# Explanation: The substring "iii" contains 3 vowel letters.

# Example 2:

# Input: s = "aeiou", k = 2

# Output: 2

# Explanation: Any substring of length 2 contains 2 vowels.

# Example 3:

# Input: s = "leetcode", k = 3

# Output: 2

# Explanation: "lee", "eet" and "ode" contain 2 vowels.


# - get substrings of length k
# - check if number of vowels in substr

# def check(s, k):
# 	i = 0
# 	j = k
# 	n = len(s)
# 	vowels = "aeiou"
# 	found = []
	
# 	while i < n and j <= n:
# 		substr = s[i:j]

# 		num = 0
# 		for x in substr:
# 			if x in vowels:
# 				num += 1
# 		found.append(num)

# 		i += 1
# 		j += 1

# 	return max(found)

# print(check('leetcode', 3)) #2
# print(check('abciiidef', 3)) #3
# print(check('aeiou', 2)) # 2

	
# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

# You must write an algorithm that runs in O(n) time and without using the division operation.

#  

# Example 1:

# Input: nums = [1,2,3,4] 

# Output: [24,12,8,6]

# Example 2:

# Input: nums = [-1,1,0,-3,3]

# Output: [0,0,9,0,0]

# procedure:
# get all elems of nums except nums[i]
# find products of them
# verify O(n) time

# from math import prod

# def products(nums):  # O(N)
# 	result = []
# 	for i, x in enumerate(nums):
# 		if i == 0:
# 			result.append(prod(nums[i+1:]))

# 		elif i > 0 and i < len(nums) - 1:
# 			new = nums[:i] + nums[i+1:]
# 			result.append(prod(new))

# 		else:
# 			result.append(prod(nums[:i]))
			
# 	return result

# print(products([1,2,3,4]))  # [24,12,8,6]
# print(products([-1,1,0,-3,3]))  # [0, 0, 9, 0, 0]












