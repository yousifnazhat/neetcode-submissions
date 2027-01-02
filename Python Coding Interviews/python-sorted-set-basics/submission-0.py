from typing import List
from sortedcontainers import SortedSet

#he elements from nums1 should be added to the sorted set,
# and then the elements from nums2 should be removed from the sorted set.
#Finally, return the first three elements of the sorted set.

#first add two lists to a sorted set
#second we should do the comparsion of the values in nums 2, 
#find the matches, remove them from the set
#return the sorted set
def get_first_three(sorted_set: SortedSet[int], nums1: List[int], nums2: List[int]) -> List[int]:
    sorted_set.update(nums1)

    for value in sorted_set:
        for nums in nums2:
            if nums == value:
                sorted_set.discard(nums)
    return sorted_set


# do not modify below this line
print(get_first_three(SortedSet(), [1, 2, 3], [4]))
print(get_first_three(SortedSet([1, 4, 7, 2, 8, 9]), [10], [1, 7, 2]))
print(get_first_three(SortedSet([1, 2, 3, 7]), [], [4, 5, 6]))
print(get_first_three(SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9]), [10, 11, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9]))
