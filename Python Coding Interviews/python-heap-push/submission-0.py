import heapq
from typing import List

# pushes the integer value onto the heap heap
def heap_push(heap: List[int], value: int) -> int:
    new_heap = [] # min heap  #print(heap[0]) # will automatically push the smallest priority 
    # we want to heapq.heappush(new_heap, value) push the arbitray value passed into that param
    #cuz mean min heap, itll return the lement with smallest priority when geiven index 0 
    heapq.heappush(new_heap, value)
    
    return(new_heap[0]) # return smallest prio 


# do not modify below this line
print(heap_push([1, 2, 3], 4))
print(heap_push([1, 2, 3], 0))
print(heap_push([1, 2, 3], 2))
print(heap_push([4, 6, 7, 8, 12, 9, 10], 2))
print(heap_push([4, 6, 7, 8, 12, 9, 10], 5))
