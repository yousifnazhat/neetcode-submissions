import heapq
from typing import List

#which takes a list of integers and returns the integers in reverse sorted order
def get_reverse_sorted(nums: List[int]) -> List[int]:
    ## take the list and push it onto the heap
    max_heap = [] #declare min healp
    results = []
    for num in nums:
        heapq.heappush(max_heap, -num) #negation of the element
    

    while max_heap:
        maxx = -heapq.heappop(max_heap) #negation of negation 
        results.append(maxx)

    return results    




# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
