from typing import List

#disallow_negatives(num: int) -> int that takes an integer and returns the integer if it is greater than or equal to 0. Otherwise, it should return 0.

#max_difference(nums: List[int]) -> int that takes a list of integers and returns the maximum difference between any two adjacent elements in the list, by subtracting the element on the left from the element on the right. In other words, it should return the maximum value of nums[i] - nums[i - 1] for all valid indices i.
#You may assume the output will always be a positive integer.
#Example: Given the list [10, 1, 3, 7], the maximum adjacent difference is 7 - 3 = 4.
#You may assume all input lists will have at least two elements.

def disallow_negatives(num: int) -> int:
    real_int = max(0,num)    
    return real_int


def max_difference(nums: List[int]) -> int:
    difference = nums[1]-nums[0]

    for i in range(1, len(nums)):
        current = nums[i] - nums[i - 1]
        
        if current > difference:
            difference = current

    return difference 


# do not modify below this line
print(disallow_negatives(-2))
print(disallow_negatives(-1))
print(disallow_negatives(0))
print(disallow_negatives(1))
print(disallow_negatives(2))

print(max_difference([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(max_difference([1, 2, 3, 4, 5, 6, 8, 9]))
print(max_difference([10, 1, 3, 7]))
print(max_difference([2, 4, 7, 5, 7, 8, 4, 2]))
