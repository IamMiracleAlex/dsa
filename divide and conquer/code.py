# Solving Problems with Divide and Conquer

# 1.  Fibonacci sequences- -using recursion

# 2. Number Factor
# Given N, find the number of ways to express N as a sum of 1,3,4.
# Example:
# N = 4
# Ans: (4), (1,3), (3,1), (1,1,1,1)

def number_factor(num):
	if num in [0, 1, 2]:
		return 1
	elif num == 3:
		return 2
	sub1 = number_factor(num - 1)
	sub2 = number_factor(num - 3)
	sub3 = number_factor(num - 4)
	return sub1 + sub2 + sub3

# print(number_factor(5))

# 3. House robber
# Given N number of houses along the street with some amount of money
# Adjacent houses cannot be stolen
# FInd the maximum amount that can stolen

def house_rubber(houses, current_house):
	if current_house >= len(houses):
		return 0
	steal_first_house = houses[current_house] + house_rubber(houses, current_house + 2)
	skip_first_house = house_rubber(houses, current_house + 1)
	return max(steal_first_house, skip_first_house)

houses = [6,7,1,30,8,2,4]
print(house_rubber(houses, 0))

# 4. Convert String
# Given S1 and S2 are strings
# Convert S2 to S1 usinf delete, insert or replace operations
# Find the minimum count of edit operations.
def findMinOperation(s1, s2, index1, index2):
    if index1 == len(s1):
        return len(s2)-index2
    if index2 == len(s2):
        return len(s1)-index1
    if s1[index1] == s2[index2]:
        return findMinOperation(s1, s2, index1+1, index2+1)
    else:
        deleteOp = 1 + findMinOperation(s1, s2, index1, index2+1)
        insertOp = 1 + findMinOperation(s1, s2, index1+1, index2)
        replaceOp = 1 + findMinOperation(s1, s2, index1+1, index2+1)
        return min (deleteOp, insertOp, replaceOp)

# print(findMinOperation("table", "tbrltt", 0, 0))

# 5. Zero One Knapsack problem
# Given the weight and profits of N items
# Find the maximum profit within given capacity of C
# Items cannot be broken
# (This is different from fractional knapsack problem since we cannot break the items fractionally. 
# We need to insert the whole item)

class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight

def zoKnapsack(items, capacity, currentIndex):
    if capacity <=0 or currentIndex < 0 or currentIndex >= len(items):
        return 0
    elif items[currentIndex].weight <= capacity:
        profit1 = items[currentIndex].profit + zoKnapsack(items, capacity-items[currentIndex].weight, currentIndex+1)
        profit2 = zoKnapsack(items, capacity, currentIndex+1)
        return max(profit1, profit2)
    else:
        return 0

mango = Item(31, 3)
apple = Item(26, 1)
orange = Item(17, 2)
banana = Item(72, 5)

items = [mango, apple, orange, banana]

# print(zoKnapsack(items, 7, 0))

# 6. Longest Common Subsequence (LCS)
# S1 and S2 are given strings
# Find the length of the longest subsequence which is common to both strings
# Subsequence: A sequence that can be driven from another sequence by deleting some elements without
# changing the order of them

def findLCS(s1, s2, index1, index2):
    if index1 == len(s1) or index2 == len(s2):
        return 0
    if s1[index1] == s2[index2]:
        return 1 + findLCS(s1, s2, index1+1, index2+1)
    else:
        op1 = findLCS(s1,s2, index1, index2+1)
        op2 = findLCS(s1,s2, index1+1, index2)
        return max(op1, op2)

# print(findLCS("elephant", "eretpat", 0, 0))

# 7. The longest Palindromic Subsequence (LPS)
# S is a given string
# Find the longest palindromic subsequence (LPS)
#  Subsequence: a sequence that can be driven from another sequence by deleting some elements without
# changing the order of them.
# Palindrome: is a string that reads the same backward as well as forward

def findLPS(s, startIndex, endIndex):
    if startIndex > endIndex:
        return 0
    elif startIndex == endIndex:
        return 1
    elif s[startIndex] == s[endIndex]:
        return 2 + findLPS(s, startIndex+1, endIndex-1)
    else:
        op1 = findLPS(s, startIndex, endIndex-1)
        op2 = findLPS(s, startIndex+1, endIndex)
        return max(op1, op2)

print(findLPS("ELRMENMET", 0, 8))

# 8. Minimum cost to reach the last cell
# 2D matrix is given
# Each cell has a cost associated with it for accessing
# We need to start from (0,0) cell and go till (n-1, n-1) cell
# We can go only to right or down cell from current cell (and not diagonally)
# Find the way in which the cost is minimum

def findMinCost(twoDArray, row, col):
    if row == -1 or col == -1:
        return float('inf')
    elif row == 0 and col == 0:
        return twoDArray[0][0]
    else:
        op1 = findMinCost(twoDArray, row-1, col)
        op2 = findMinCost(twoDArray, row, col-1)
        return twoDArray[row][col] + min(op1,op2)

TwoDList = [[4,7,8,6,4],
           [6,7,3,9,2],
           [3,8,1,2,4],
           [7,1,7,3,7],
           [2,9,8,9,3]
           ]

# print(findMinCost(TwoDList, 4,4))

# 9. Number of paths to reach the last cell with given cost
# 2D matrix given
# Each cell has a cost associated with it for accessing
# We need to start from (0,0) cell and go till (n-1, n-1) cell
# We can go only to right or down cell from current cell
# We are given total cost to reach the cell
# Find the number of ways to reach the end of the matrix with given "total cost" 

def numberOfPaths(twoDArray, row, col, cost):
    if cost < 0:
        return 0
    elif row == 0 and col == 0:
        if twoDArray[0][0] - cost == 0:
            return 1
        else:
            return 0
    elif row == 0:
        return numberOfPaths(twoDArray, 0, col-1, cost - twoDArray[row][col] )
    elif col == 0:
        return numberOfPaths(twoDArray, row-1, 0, cost - twoDArray[row][col] )
    else:
        op1 = numberOfPaths(twoDArray, row -1, col, cost - twoDArray[row][col] )
        op2 = numberOfPaths(twoDArray, row, col-1, cost - twoDArray[row][col] )
        return op1 + op2


TwoDList = [[4,7,1,6],
           [5,7,3,9],
           [3,2,1,2],
           [7,1,6,3]
           ]

# print(numberOfPaths(TwoDList, 3,3, 25))