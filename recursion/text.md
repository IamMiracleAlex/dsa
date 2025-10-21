# Recursion
A way of solving a problem by having the function call itself


## Characteristics
- Performing the same operation multiple times with different inputs
- In each step, we try smaller inputs to make the problem smaller
- Base condition to stop recursion


You can increase recursion stack limit in python
```python

import sys

sys.setrecursionlimit(10000) #default is about 1000
```
However, endeavour to prevent such situation

## rules
- Recursive case - the flow
- Base case - stopping criterion
- Unintentional case - the constraint


## Time complexity
- A single recursive call -- is usally O(n)
- A double recursive call is O(2^n)