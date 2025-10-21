from array import array
from operator import le

# int array
int_arr = array('i', [1,2,3])

# str array
str_arr = array('u', "hello",)

# assignment
int_arr[2] = 4

# insert
int_arr.insert(2, 4)

#access
int_arr[1]

# traverse
for x in int_arr: ...

# search
n = 4
if n in int_arr: print(int_arr.index(n))


# Two dimensional arrays
import numpy as np

twod = [[1,2], [1,3]]
td_arr = np.array(twod)

# insert - 2D
new_2d_arr = np.insert(arr=td_arr, obj=0, values=[0,0], axis=0)

# append - 2D
new_2d_arr = np.append(arr=td_arr, values=[[4,5]], axis=0)

# access
td_arr[0][1]

# traverse
for i in td_arr:
	for j in i:
		...
		# print(j)

# search
x = 2
for i in td_arr:
	if x in i:
		...
		# print("x:", x)

# delete
new_arr = np.delete(td_arr, 0, axis=0)


# Find the missing number in an integer array of 1 to 100
def missing_number(arr):
	d1 = arr[1] - arr[0]
	d2 = arr[2] - arr[1]
	d3 = arr[-1] - arr[-2]
	d = d1 if d1 == d2 else d3
	a = arr[0]
	n = arr[-1]

	# sum of n series formulas
	# sn = (n / 2) * (2 * a + ( n - 1 ) * d )
	sn = n * (n + 1) / 2
	return round(sn - sum(arr))


# Find two numbers that sum to a target
def twoSum(numbers, target):
    l, r = 0, len(numbers) - 1
    while l < r:
        cur_sum = numbers[l] + numbers[r]
        if cur_sum > target:
            r -= 1
        elif cur_sum < target:
            l += 1
        else:
            return [l+1, r+1]


def two_sum(numbers, target):
    i = 0
    j = 1
    n = len(numbers)
    while i < n and j <= n:

        if (numbers[i] + numbers[j]) == target:
            return [i, j]
        j += 1
        if j == n :
            i += 1
            j = 0


# Find the maximum product of two integers in an array where all elements are positive
def find_max_product(arr):
	arr.sort()
	return arr[-1] * arr[-2]


# Check if all elements are unique or repeated
def check_unique(arr):
	return len(arr) == len(set(arr))


# Given two lists, check if one is a permutation of the other
def check_permutation(lst1, lst2):
	return sorted(lst1) == sorted(lst2)


# Given an NxN matrix, write a function to rotate the matrix by 90 degrees
def rotate_matrix(matrix):
	# matrix is 2 dimensional
	n = len(matrix)
	for layer in range(n//2):
		first = layer
		last = n - layer -1
		for i in range(first, last):
			top = matrix[layer][i]
			matrix[layer][i] = matrix[-i-1][layer]
			matrix[-i-1][layer] = matrix[-layer-1][-i-1]
			matrix[-layer-1][-i-1] = matrix[i][-layer-1]
			matrix[i][-layer-1] = top
	return matrix


# Write a function that takes a list and returns a new list that contains all but the first and last elements.
def middle(lst):
    return lst[1:-1]


# Given 2D list calculate the sum of diagonal elements.
def sum_diagonal(matrix):
	total = 0
	position = 0
	for row in matrix:
		total += row[position]
		position += 1

	return total


# Write a function to find the duplicate number on given integer array/list.
def find_duplicate(arr):
	return sum(arr) - sum(set(arr))


# Write a function to remove the duplicate number on given integer array/list.
def find_duplicate(arr):
	return list(set(arr))


# find pairs that sum to a target and print their arithmetic
def pairSum(myList, sum):
    result = []
    for i in range(len(myList)):
        for j in range(i+1,len(myList)):
            if myList[i] + myList[j] == sum:
                result.append(str(myList[i]) +"+"+ str(myList[j]))
    return result


# In this task, you need to restore a string from a list of its copies. You will receive an array of strings. 
# All of them are supposed to be the same as the original but, unfortunately, they were corrupted which means
# some of the characters were replaced with asterisks ("*").
# You have to restore the original string based on non-corrupted information you have. 
# If in some cases it is not possible to determine what the original character was, use "#" character as a 
# special marker for that. If the array is empty, then return an empty string.
# input = ["a*cde", "*bcde", "abc*e"]
# result = "abcde"
# input = ["a*c**", "**cd*", "a*cd*"]
# result = "a#cd#"
def assemble(arr):
    if not arr:
        return ""
    return "".join(list(map(lambda *args: next((x for x in args if x != "*"), "#"), *arr)))
    

# Complete the method which returns the number which is most frequent in the given input array.
# If there is a tie for most frequent number, return the largest number among them.
# [12, 10, 8, 12, 7, 6, 4, 10, 12]              -->  12
# [12, 10, 8, 12, 7, 6, 4, 10, 12, 10]          -->  12
# [12, 10, 8, 8, 3, 3, 3, 3, 2, 4, 10, 12, 10]  -->   3

from collections import Counter
from operator import itemgetter
def highest_rank(arr):
    mc = Counter(arr).most_common()
    most_com_appr = max(mc, key=itemgetter(1))[1]
    res = max([x for x, y in mc if y == most_com_appr])
    
    return res


# Given an array of integers of any length, return an array that has 1 added to the value represented by the array.
# the array can't be empty, only non-negative, single digit integers are allowed
# Return None for invalid inputs.
# Valid arrays:
# [4, 3, 2, 5] would return [4, 3, 2, 6]
# [1, 2, 3, 9] would return [1, 2, 4, 0]
# [9, 9, 9, 9] would return [1, 0, 0, 0, 0]
# [0, 1, 3, 7] would return [0, 1, 3, 8]
# Invalid arrays:
# [1, -9] is invalid because -9 is not a non-negative integer
# [1, 2, 33] is invalid because 33 is not a single-digit integer

def up_array(arr):
    if not arr:
        return None
    ll = []
    for x in arr:
        if isinstance(x, int) and len(str(x)) == 1:
            ll.append(str(x))   
        else:
            return None

    width = len(ll)
    num = int("".join(ll)) + 1
    return [int(x) for x in str(num).zfill(width)]


# Given an array of integers nums, return the number of good pairs.
# A pair (i, j) is called good if nums[i] == nums[j] and i < j.
# Example 1:
# Input: nums = [1,2,3,1,1,3]
# Output: 4
# Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.

def good_pair(nums: list):
	res = []
	i = 0
	j = 1
	n = len(nums)

	while i < n and j < n:
		if nums[i] == nums[j]:
			res.append((i, j))
		
		if j == n - 1:
			i += 1
			j = i
		j += 1
	return len(res)

# Write a function with the signature shown below:
# returns true  / True if every element in an array is an integer or a float with no decimals.
# returns true  / True if array is empty.
# returns false / False for every other input.

from decimal import Decimal
def is_int_array(arr):
    if arr == []: return True
    if not arr: return False
    return all([isinstance(x, (int, float)) and abs(Decimal(x).as_tuple().exponent) < 2 for x in arr])


# We at [SomeLargeCompany] have decided to expand on the functionality of our online text editor.
# We have written a new function that accepts a phrase, a word and an array of indexes. We want this function 
# to return the phrase, with the word inserted at each of the indexes given by the array.
# insert_at_indexes("I like codewars! It makes me happy."," really",[1, 28]) 

def insert_at_indexes(phrase, word, indexes): 
    for i, c in enumerate(indexes): 
        if i > 0:
            c = c + (i * len(word))
        phrase = phrase[:c] + word + phrase[c:]
    return phrase

# In this simple Kata your task is to create a function that turns a string into a Mexican Wave. 
# You will be passed a string and you must return that string in an array where an uppercase letter is a person standing up. 
# The input string will always be lower case but maybe empty.
# If the character in the string is whitespace then pass over it as if it was an empty seat
# wave("hello") => ["Hello", "hEllo", "heLlo", "helLo", "hellO"]
# wave("two words") =>  ["Two words", "tWo words", "twO words", "two Words", "two wOrds", "two woRds", "two worDs", "two wordS"]

def wave(word):
	new = []
	i = 0
	for word in [word] * len(word):
		s = ""
		for j, c in enumerate(word):
			if not c.isspace() and i == j:
				s += c.upper()
			elif i != j:
				s += c
			elif c.isspace() and i == j:
				s = ""
				break
		if s:
			new.append(s)
		
		i += 1
	return new
# or
def wave(str):
    return [ str[:i] + c.upper() + str[i+1:] for i, c in enumerate(str) if c.isalpha() ]

# In this kata you have to write a method that folds a given array of integers by the middle x-times.
# An example says more than thousand words:
# Fold 1-times:
# [1,2,3,4,5] -> [6,6,3]
# A little visualization (NOT for the algorithm but for the idea of folding):

#  Step 1         Step 2        Step 3       Step 4       Step5
#                      5/           5|         5\          
#                     4/            4|          4\      
# 1 2 3 4 5      1 2 3/         1 2 3|       1 2 3\       6 6 3
# ----*----      ----*          ----*        ----*        ----*

# Fold 2-times:
# [1,2,3,4,5] -> [9,6]

from itertools import zip_longest

def fold_array(array, runs):
    array = array.copy()
    n = len(array)
   
    if runs == 0:
        return array
    elif n % 2:
        array = [x+y for x,y in zip_longest(array[:n//2+1], array[n//2 + 1:][::-1], fillvalue=0)]
        runs = runs - 1
    else:
        array = [x+y for x,y in zip(array[:n//2], array[n//2:][::-1])]
        runs = runs - 1
    return fold_array(array, runs)

# Write a function that returns a (custom) FizzBuzz sequence of the numbers 1 to 100.
# The function should be able to take up to 4 arguments:
# The 1st and 2nd arguments are strings, "Fizz" and "Buzz" by default;
# The 3rd and 4th arguments are integers, 3 and 5 by default.
# Thus, when the function is called without arguments, it will return the classic FizzBuzz sequence up to 100:
# [ 1, 2, "Fizz", 4, "Buzz", "Fizz", 7, ... 14, "FizzBuzz", 16, 17, ... 98, "Fizz", "Buzz" ]
# When the function is called with (up to 4) arguments, it should return a custom FizzBuzz sequence, for example:
# ('Hey', 'There')      -->  [ 1, 2, "Hey", 4, "There", "Hey", ... ]
# ('Foo', 'Bar', 2, 3)  -->  [ 1, "Foo", "Bar", "Foo", 5, "FooBar", 7, ... ]

def fizz_buzz_custom(string_one='Fizz', string_two='Buzz', num_one=3, num_two=5): 
    arr = []
    for i in range(1,101):
        x = ""
        if  i % num_one == 0:
            x += string_one
        elif i % num_two == 0:
            x += string_two
        arr.append(x or i)
    return arr

# Given three arrays of integers, return the sum of elements that are common in all three arrays.
# For example:
# common([1,2,3],[5,3,2],[7,3,2]) = 5 because 2 & 3 are common in all 3 arrays
# common([1,2,2,3],[5,3,2,2],[7,3,2,2]) = 7 because 2,2 & 3 are common in the 3 arrays

from collections import Counter

def common(a, b, c):
   s = set(a).intersection(b).intersection(c)
   t = 0
   a1 = Counter(a)
   b1 = Counter(b)
   c1 = Counter(c)
   for x in s:
      if a1[x] == b1[x] == c1[x]:
        t += (c1[x] * x)
      else:
        t += min(a1[x], b1[x], c1[x]) * x
   return t

def common(a,b,c):
    return sum((Counter(a) & Counter(b) & Counter(c)).elements())

 
# Given an array (arr) as an argument complete the function countSmileys that should return the total number of smiling faces.
# Rules for a smiling face:
# Each smiley face must contain a valid pair of eyes. Eyes can be marked as : or ;
# A smiley face can have a nose but it does not have to. Valid characters for a nose are - or ~
# Every smiling face must have a smiling mouth that should be marked with either ) or D
# No additional characters are allowed except for those mentioned.
# Valid smiley face examples: :) :D ;-D :~)
# Invalid smiley faces: ;( :> :} :]
def count_smileys(arr):
    c = 0
    eyes = [":", ";"]
    nose = [ "-", "~"]
    mouth = [")", "D"]
    for x in arr:
        if len(x) == 3 and x[0] in eyes and x[1] in nose and x[2] in mouth:
            c +=1
        elif len(x) == 2 and x[0] in eyes and x[1] in mouth:
            c += 1
    return c

from re import findall
def count_smileys(arr):
    return len(list(findall(r"[:;][-~]?[)D]", " ".join(arr))))

# You live in the city of Cartesia where all roads are laid out in a perfect grid. 
# You arrived ten minutes too early to an appointment, so you decided to take the opportunity 
# to go for a short walk. The city provides its citizens with a Walk Generating App on their phones -- 
# everytime you press the button it sends you an array of one-letter strings representing directions to 
# walk (eg. ['n', 's', 'w', 'e']). You always walk only a single block for each letter (direction) and 
# you know it takes you one minute to traverse one city block, so create a function that will return true 
# if the walk the app gives you will take you exactly ten minutes (you don't want to be early or late!)
#  and will, of course, return you to your starting point. Return false otherwise.

def is_valid_walk(walk):
    return walk.count("n") == walk.count("s") and walk.count("e") == walk.count("w") and len(walk) == 10
     