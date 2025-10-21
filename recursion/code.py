# import sys

# sys.setrecursionlimit(10000) #default is 1000
# sys.getrecursionlimit() # to get value

def factorial(n):
	# the constraint
	assert n >= 0 and type(n) is int, "The number must be a positive integer"

	if n in [0, 1]: # stopping criterion
		return 1
	
	return n * factorial(n-1) # Recursive case (the flow)


def fibonacci(n):
	assert n >= 0 and type(n) is int, "The number must be a positive integer"

	if n in [0, 1]:
		return n
	
	return fibonacci(n-1) + fibonacci(n-2)


def sum_of_digits(n):
	assert n >= 0 and type(n) is int, "The number must be a positive integer"

	if n in [0, 1]:
		return n
		
	return n % 10 + sum_of_digits(int(n / 10))

def power(base, exp):
	# x^n = x * x^n-1

	assert type(exp) is int, "The exp must be a positive integer"
	if exp == 0: # x^0 = 1
		return 1
	elif exp < 0:
		return 1/base * power(base, exp+1)

	return base * power(base, exp-1)

def gcd(a, b):
	# greatest common divisor using euclidean algo

	assert type(a) is int and type(b) is int, "The numbers must be integers"

	if b < 0:
		b = -1 * b
	
	if a < 0:
		a = -1 * a

	if b == 0:
		return a

	return gcd(b, a%b)


def decimal_to_binary(n):
	# f(n) = n mod 2 + 10 * f(n/2)

	assert type(n) is int, "The number must be an integer"

	if n == 0:
		return 0

	return n%2 + 10 * decimal_to_binary(n/2)


# Write a function called stringifyNumbers which takes in an object and finds all of the values which are numbers and converts them to strings.
# obj = {
#   "num": 1,
#   "test": [],
#   "data": {
#     "val": 4,
#     "info": {
#       "isRight": True,
#       "random": 66
#     }
#   }
# }
def stringifyNumbers(obj):
	for key in obj:
		if type(obj[key]) is int:
			obj[key] = str(obj[key])
		elif type(obj[key]) is dict:
			obj[key] = stringifyNumbers(obj[key])
	return obj


# productOfArray([1,2,3]) #6
# productOfArray([1,2,3,10]) #60
def productOfArray(arr):
    if len(arr) == 2:
        return arr[0] * arr[1]
    return arr[0] * productOfArray(arr[1:])


# Write a function called recursiveRange which accepts a number and adds up all the numbers from 0 to the number passed to the function.
# recursiveRange(6) # 21
# recursiveRange(10) # 55 
def recursiveRange(num):
    if num == 1:
        return num
    return num + recursiveRange(num-1)


# Write a recursive function called reverse which accepts a string and returns a new string in reverse.
# reverse('python') # 'nohtyp'
# reverse('appmillers') # 'srellimppa'
def reverse(strng):
    if len(strng) == 1:
        return strng
    return strng[-1] + reverse(strng[:-1])

# Write a recursive function called isPalindrome which returns true if the string passed to it is a palindrome (reads the same forward and backward). Otherwise it returns false.
# isPalindrome('foobar') # false
# isPalindrome('tacocat') # true
def reverse(strng):
	if len(strng) == 1:
		return strng
	return strng[-1] + reverse(strng[:-1])

def isPalindrome(strng):
    
    return strng == reverse(strng)

# Write a recursive function called someRecursive which accepts an array and a callback. The function returns true if a single value in the array returns true when passed to the callback. Otherwise it returns false.
# someRecursive([4,6,8,9], isOdd) # true
# someRecursive([4,6,8], isOdd) # false
def isOdd(num):
    if num%2==0:
        return False
    else:
        return True
        
def someRecursive(arr, cb):
    if len(arr) == 1:
        return cb(arr[0])
	
    if cb(arr[0]):
        return True
    
    return someRecursive(arr[1:], cb) 


# Write a recursive function called flatten which accepts an array of arrays and returns a new array with all values flattened.
# flatten([1, 2, 3, [4, 5]]) # [1, 2, 3, 4, 5]
# flatten([1, [2, [3, 4], [[5]]]]) # [1, 2, 3, 4, 5]
# flatten([[1], [2], [3]]) # [1, 2, 3]
# flatten([[[[1], [[[2]]], [[[[[[[3]]]]]]]]]]) # [1, 2, 3]
def flatten(arr):
	outer = []

	for x in arr:
		if type(x) is list:
			outer.extend(flatten(x))
		else:
			outer.append(x)
	
	return  outer


# Write a recursive function called capitalizeFirst. Given an array of strings, capitalize the first letter of each string in the array.
# capitalizeFirst(['car', 'taco', 'banana']) # ['Car','Taco','Banana']
def capitalizeFirst(arr):
    new = []
    if len(arr) == 0:
        return new
    
    new.append(arr[0].capitalize())
    return new + capitalizeFirst(arr[1:])


# Write a recursive function called nestedEvenSum. Return the sum of all even numbers in an object which may contain nested objects.
# obj1 = {
#   "outer": 2,
#   "obj": {
#     "inner": 2,
#     "otherObj": {
#       "superInner": 2,
#       "notANumber": True,
#       "alsoNotANumber": "yup"
#     }
#   }
# }

# obj2 = {
#   "a": 2,
#   "b": {"b": 2, "bb": {"b": 3, "bb": {"b": 2}}},
#   "c": {"c": {"c": 2}, "cc": 'ball', "ccc": 5},
#   "d": 1,
#   "e": {"e": {"e": 2}, "ee": 'car'}
# }
# nestedEvenSum(obj1) # 6
# nestedEvenSum(obj2) # 10

def nestedEvenSum(obj, sum=0):
	for key in obj:
		if type(obj[key]) is int and obj[key] % 2 == 0:
			sum += obj[key]
		elif type(obj[key]) is dict:
			sum += nestedEvenSum(obj[key])
	
	return sum


# Write a recursive function called capitalizeWords. Given an array of words, return a new array containing each word capitalized.
# words = ['i', 'am', 'learning', 'recursion']
# capitalizeWords(words) # ['I', 'AM', 'LEARNING', 'RECURSION']
def capitalizeWords(arr):
	if len(arr) == 1:
		return [arr[0].upper()]

	return [arr[0].upper()] + capitalizeWords(arr[1:])


# Write a function called collectStrings which accepts an object and returns an array of all the values in the object that have a typeof string.
# obj = {
#   "stuff": 'foo',
#   "data": {
#     "val": {
#       "thing": {
#         "info": 'bar',
#         "moreInfo": {
#           "evenMoreInfo": {
#             "weMadeIt": 'baz'
#           }
#         }
#       }
#     }
#   }
# }
 
# collectStrings(obj) # ['foo', 'bar', 'baz']

def collectStrings(obj):
	outer = []
	for key in obj:
		if type(obj[key]) is str:
			outer.append(obj[key])
		elif type(obj[key]) is dict:
			outer.extend(collectStrings(obj[key]))
	return outer    # TODO


