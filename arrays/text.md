# Arrays

## Definition
An arryay is a data structure consisting of a collection of elements each identified by atleast one index. It has a fixed size and elements are of same data type.

## characteristics
- Arrays stores data of a specific type
- Elements of the array are located next to each other (even in memory- contigous)
- Each element has a unique index
- The size of array is predefined

## types of array
- one dimensional
- two dimensional
- three dimensional

## how create an array
- assign to a variable
- define the type of elements it will store
- define it's length

## advantages of an array
- Elements can be accessed speedily


## disadvanges of array
- only stores emplements of a fixed type
- has a fixed length and this can lead to memory leak when there isn't enough elements to fill the reserved space.


## time complexity
- Array creation - O(1) time complexity, O(mn) space complexity
- Inserting a column/row - O(mn)/O(1) time complexity, O(1) space complexity
- Traversing array - O(mn) time complexity, O(1) space complexity
- Accessing array - O(1) time complexity, O(1) space complexity
- Search array - O(mn) time complexity, O(1) space complexity 
- delete value - O(mn)/O(1) time complexity, O(1) space complexity 


## when to use arrays
- when we want to store several elements of same data type
- When we want a fast random access to our data

## when to avoid arrays
- When we want to store elements of different types
- When we can't deal with array memory reservations