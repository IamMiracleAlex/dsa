# Dynamic programming
This is an algorithmic approach for solving an optimization problem by breaking it down into simpler subproblems and utilizing the fact that the optimal solution to the overal problem depends upon the optimal solution to its subproblems

## Properties
- Optimal substructure
- Overlapping sub problem

## Solution technices
- top down approach
- buttom up with tabulation

### Top Down with Memoization: 
Solve the bigger problem by recursivelt finding the solution to smaller subproblems. Whenever we solve a sub-problem, we cache its result so that we don't end up solving it repeatedly if it's called multiple times. This technique of storing results of already solved subproblems is called memoization.

### Bottom Up with Tabulation:
Tabulation is the opposite of the top down approach and avoids recursion. In this approach, we solve the problem "bottom-up" (i.e by solving all the related subproblems first). This is done by filling up a table.
Based on the results in the table, the solution to the top/original problem is then computed.

##### Can merge be sort be solved using dynamic programming?
- It has optimal substructure
- However, does not have an overlapping substructure
- Hence, the answer is NO.