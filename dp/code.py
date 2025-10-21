# Target Sum
# https://leetcode.com/problems/target-sum/
'''
Input: nums = [1,1,1,1,1], target = 3
Output: 5
Explanation: There are 5 ways to assign symbols to make the sum of nums be target 3.
-1 + 1 + 1 + 1 + 1 = 3
+1 - 1 + 1 + 1 + 1 = 3
+1 + 1 - 1 + 1 + 1 = 3
+1 + 1 + 1 - 1 + 1 = 3
+1 + 1 + 1 + 1 - 1 = 3
'''

def target_sum_ways(nums: list, target: int):
	dp = {}, # {index, total} - > # of ways

	def backtrack(i, total):
		if i == len(nums):
			return 1 if total == target else 0
		
		if (i, total) in dp:
			return dp[(i, total)]
		
		dp[(i, total)] = (backtrack(i+1, total + nums[i]) + backtrack(i+1, total - nums[i]))
	
		return dp[(i, total)] 

	return backtrack(0, 0)


# Climbing Stairs
# https://leetcode.com/problems/climbing-stairs/
'''
Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
'''
def climb_stairs(n):
	one, two = 1, 1
	for i in range(n-1):
		temp = one
		one = one + two
		two = temp
	
	return one


# find the number of ways to express n as a sum of 1, 3, 4
# buttom up approach, time O(N)
def number_factor(n):
	temp_arr = [1,1,1,2]
	for i in range(4, n+1):
		temp_arr.append(temp_arr[i-1] + temp_arr[i-3] + temp_arr[i-4])
	
	return temp_arr[n]

# top down approach, time O(N)
def number_factor2(n: int, memo: dict):
	if n in (0, 1, 2):
		return 1
	if n == 3:
		return 2
	
	memo[n] = number_factor(n-1, memo) + number_factor(n-3, memo) + number_factor(n-4, memo) 
	return memo[n]


# g(n) = g(n-1) - g(n-2)
def gibonacci(n, x, y):
	temp_arr = [x, y]

	for i in range(2, n+1):
		temp_arr.append(temp_arr[i-1] - temp_arr[i-2])

	return temp_arr[n]


def fib_iter(n):
 
    assert n >= 0, 'n must be positive integer'

    fib_1 = 0
    fib_2 = 1
    res = 0
    if n <= 1:
        return n
    for _ in range(n-1):
        res = fib_1 + fib_2
        fib_1 = fib_2
        fib_2 = res
    return res


# bottom up with tabulation, time O(N)
def fib_list(n):

    assert n >= 0, 'n must be a positive integer'

    list_results = [0, 1]
    for i in range(2, n+1):
        list_results.append(list_results[i-1] + list_results[i-2])
    return list_results[n]

# top down memoization approach, time O(N)
def fib_memo(n: int, memo: dict):
	if n == 1:
		return 0
	if n == 2:
		return 1
	if not n in memo:
		memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
	return memo[n]


# top buttom approach
def house_rubber(houses, current_index, temp_dict):
	if current_index >=  len(houses):
		return 0
	if not current_index in temp_dict:
		steal_first_house = houses[current_index] + house_rubber(houses, current_index + 2, temp_dict)
		skip_first_house = house_rubber(houses, current_index+1, temp_dict)
		temp_dict[current_index] = max(steal_first_house, skip_first_house)
	return temp_dict[current_index]

# buttom up approach
def house_rubber2(houses):
	temp_arr = [0] * (len(houses) + 2)
	for i in range(len(houses)-1, -1, -1):
		temp_arr[i] = max(houses[i] + temp_arr[i+2], temp_arr[i+1])
	return temp_arr[0]


# Convert String using Bottom Up
# Problem Statement
# S1 and S2 are given strings
# Convert S2 to S1 using delete, insert or replace operations
# Create a function using Bottom Up approach to find the minimum count of edit operation

def findMinOperationBU(s1, s2, tempDict):
    for i1 in range(len(s1)+1):
        dictKey = str(i1)+'0'
        tempDict[dictKey] = i1
    for i2 in range(len(s2)+1):
        dictKey = '0'+str(i2)
        tempDict[dictKey] = i2
    
    for i1 in range(1,len(s1)+1):
        for i2 in range(1,len(s2)+1):
            if s1[i1-1] == s2[i2-1]:
                dictKey = str(i1)+str(i2)
                dictKey1 = str(i1-1)+str(i2-1)
                tempDict[dictKey] = tempDict[dictKey1]
            else:
                dictKey = str(i1)+str(i2)
                dictKeyD = str(i1-1)+str(i2)
                dictKeyI = str(i1)+str(i2-1)
                dictKeyR = str(i1-1)+str(i2-1)
                tempDict[dictKey] = 1 + min(tempDict[dictKeyD], min(tempDict[dictKeyI],tempDict[dictKeyR]))
    dictKey = str(len(s1))+str(len(s2))
    return tempDict[dictKey]


# Zero One Knapsack - Top Down
# Given the weights and profits of N items and these items cannot be broken into the pieces. 
# Create a function to find the maximum profit within given capacity of C using Top Down method.

class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight
 
def zoKnapsack(items, capacity, currentIndex, tempDict):
    dictKey = str(currentIndex) + str(capacity)
    if capacity <=0 or currentIndex < 0 or currentIndex >= len(items):
        return 0
    elif dictKey in tempDict:
        return tempDict[currentIndex]
    elif items[currentIndex].weight <= capacity:
        profit1 = items[currentIndex].profit + zoKnapsack(items, capacity-items[currentIndex].weight, currentIndex+1, tempDict)
        profit2 = zoKnapsack(items, capacity, currentIndex+1, tempDict)
        tempDict[dictKey] = max(profit1, profit2)
        return tempDict[dictKey]
    else:
        return 0

# Zero One Knapsack - Bottom Up

def zoKnapsackBU(profits, weights, capacity):
    if capacity <= 0 or len(profits) == 0 or len(weights) != len(profits):
        return 0
    numberOfRows = len(profits) + 1
    dp = [[None for i in range(capacity+2)] for j in range(numberOfRows)]
    for i in range(numberOfRows):
        dp[i][0] = 0
    for i in range(capacity+1):
        dp[numberOfRows-1][i] = 0
    for row in range(numberOfRows-2, -1, -1):
        for column in range(1,capacity+1):
            profit1 = 0
            profit2 = 0
            if weights[row] <= column:
                profit1 = profits[row] + dp[row + 1][column - weights[row]]
            profit2 = dp[row + 1][column]
            dp[row][column] = max(profit1, profit2)
    return dp[0][capacity]
